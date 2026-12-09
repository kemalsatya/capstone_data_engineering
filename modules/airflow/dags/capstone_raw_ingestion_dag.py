"""Pipeline capstone end-to-end: sumber (SRC-01..SRC-12) -> raw -> Apache Hop (stg -> vault -> BV -> mart).

Alur:
  check_src09_manual -> plan_sources -> has_work -> download_sources -> load_raw
      -> save_update_baseline -> run_hop_stg -> dq_gate -> run_hop_vault_bv -> run_hop_mart

* check_src09_manual   : memastikan file SRC-09 (unduhan manual Komdigi) sudah ada.
* plan_sources         : menentukan sumber mana yang diproses (lihat "Mode" di bawah).
* has_work             : short-circuit; bila tidak ada sumber yang perlu diproses, semua task
                         sesudahnya dilewati (tidak ada batch raw baru, mart tidak dibangun ulang).
* download_sources     : workspace/python/ingestion/api_ingest.py (unduh sumber via API).
* load_raw             : workspace/python/run_ingestion.py (COPY ke raw.src_*).
* save_update_baseline : update_check.py --save; mencatat ETag/last_modified HANYA setelah load_raw
                         sukses, supaya unduhan yang gagal tetap terdeteksi sebagai "ada update"
                         pada run berikutnya.
* run_hop_stg         : wf_stg_master.hwf (Staging + DQ; baris CRITICAL masuk dq.quarantine_records).
* dq_gate              : workspace/python/dq_gate.py; menggagalkan rantai bila batch terakhir sebuah
                         sumber punya karantina/isu CRITICAL atau staging-nya jauh lebih kecil dari raw.
                         Tanpa gerbang ini, data rusak tetap sampai ke vault dan TRUNCATE+rebuild mart.
* run_hop_vault_bv     : wf_vault_bv_master.hwf (Raw Vault -> Business Vault).
* run_hop_mart         : wf_mart_load.hwf (Star Schema Mart).
  Ketiga task Hop berurutan setara wf_capstone_e2e_master.hwf; dipecah agar gerbang DQ bisa
  disisipkan di antara staging dan vault.

Mode
* Terjadwal (tanggal 1 tiap bulan 02:00 WIB, `only` kosong dan `force` False):
  update_check.py membandingkan versi sumber dengan baseline di
  workspace/evidence/csv/02_Sources_Manifest.csv. Hanya sumber yang berubah (atau belum punya
  baseline) yang diunduh ulang (--force) dan dimuat sebagai batch raw baru.
  Sumber yang tidak bisa dicek otomatis (SRC-05, SRC-08, SRC-09) dilewati kecuali
  `refresh_uncheckable` = True.
* Manual (`only` diisi atau `force` True): update_check dilewati. Sumber di `only` (kosong = semua)
  diunduh dan dimuat; `force` menentukan apakah file yang sudah ada diunduh ulang.

Parameter saat Trigger manual:
* only                : daftar sumber dipisah koma, mis. "SRC-07,SRC-08". Kosong = semua.
* force               : True = unduh ulang walau file sudah ada (mode manual, semua sumber bila `only` kosong).
* refresh_uncheckable : ikutkan SRC-05/08/09 pada run terjadwal (muat ulang batch baru tiap run).
* run_hop             : False = berhenti di raw (perilaku DAG versi lama); gerbang DQ ikut dilewati.
* dq_gate_mode        : enforce (default, gagal bila ada pelanggaran) | warn (laporkan, lanjut) | off.
* max_quarantine_pct  : batas % baris raw yang boleh terkarantina per sumber (default 0 = tidak boleh ada).
* min_stg_pct         : batas minimum % (baris stg + karantina) terhadap raw per sumber (default 90).

Catatan:
* Setiap run load_raw menambahkan batch BARU ke raw.* (data lama tidak dihapus). Karena itu load_raw
  sengaja tanpa retry otomatis.
* Bila dq_gate gagal: audit dq.quarantine_records (laporan gerbang menampilkan aturan teratas),
  perbaiki sumber, lalu trigger ulang DAG ini dengan only=SRC-xx (batch raw baru menjadi batch
  terbaru yang dibaca staging). Batas yang terlalu ketat bisa dilonggarkan lewat parameter di atas.
* Bila tahap Hop lain gagal, raw sudah termuat. Jalankan ulang tahap itu saja lewat DAG
  `capstone_hop_sample` (pilih workflow), jangan trigger ulang DAG ini.
* update_check.py --save menulis ke 02_Sources_Manifest.csv (berkas evidence di repo).
"""
import json
import subprocess
import sys
from datetime import timedelta

import pendulum

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG, Param, get_current_context, task

WS = "/opt/lab/workspace"
API_INGEST = f"{WS}/python/ingestion/api_ingest.py"
UPDATE_CHECK = f"{WS}/python/ingestion/update_check.py"
RUN_INGESTION = f"{WS}/python/run_ingestion.py"
DQ_GATE = f"{WS}/python/dq_gate.py"
DATA_ROOT = f"{WS}/data/Sumber Data"

# Jadwal: tanggal 1 tiap bulan pukul 02:00 WIB. Ganti ke None untuk trigger manual saja,
# mis. "0 2 * * 1" untuk tiap Senin 02:00.
SCHEDULE = "0 2 1 * *"
TZ = pendulum.timezone("Asia/Jakarta")

# Sumber tanpa ETag/versi yang bisa dibandingkan (lihat UNCHECKABLE di update_check.py).
UNCHECKABLE = ("SRC-05", "SRC-08", "SRC-09")

# Hop berjalan native di container Airflow (project capstone-local didaftarkan bootstrap.sh).
# -s LAB_DB_PASSWORD wajib: lab-postgres.json memakai ${LAB_DB_PASSWORD} (sama dengan README).
def hop_cmd(workflow: str) -> str:
    """Perintah Hop untuk satu workflow; dilewati bila param run_hop = False."""
    return (
        "{% if params.run_hop %}"
        "cd /opt/hop && ./hop-run.sh -j capstone-local -e docker-local -r local "
        "-s LAB_DB_PASSWORD=$LAB_DB_PASSWORD "
        f"-f {WS}/hop-project/workflows/{workflow}.hwf"
        f"{{% else %}}echo 'run_hop=False, {workflow} dilewati'{{% endif %}}"
    )

# Rencana dari task plan_sources (dict: run, only, force, mode).
PLAN = "{% set plan = ti.xcom_pull(task_ids='plan_sources') %}"
ONLY_ARG = '{% if plan.only %}--only "{{ plan.only }}"{% endif %}'
FORCE_ARG = "{% if plan.force %}--force{% endif %}"

with DAG(
    dag_id="capstone_raw_ingestion",
    description="Download sumber data (hanya yang berubah) -> raw.src_* -> Hop E2E sampai mart",
    start_date=pendulum.datetime(2026, 12, 1, tz=TZ),
    schedule=SCHEDULE,
    catchup=False,
    max_active_runs=1,
    params={
        "only": Param("", type="string", description="Mis. SRC-07,SRC-08. Kosong = semua sumber"),
        "force": Param(False, type="boolean", description="Unduh ulang walau file sudah ada"),
        "refresh_uncheckable": Param(
            False, type="boolean",
            description="Run terjadwal: ikutkan SRC-05/08/09 yang tidak bisa dicek versinya",
        ),
        "run_hop": Param(True, type="boolean", description="Jalankan Hop (stg -> mart) setelah raw dimuat"),
        "dq_gate_mode": Param(
            "enforce", type="string", enum=["enforce", "warn", "off"],
            description="Gerbang DQ setelah staging: enforce = gagalkan rantai, warn = laporkan saja",
        ),
        "max_quarantine_pct": Param(
            0.0, type="number", minimum=0, maximum=100,
            description="Gerbang DQ: batas % baris raw terkarantina per sumber (0 = tidak boleh ada)",
        ),
        "min_stg_pct": Param(
            90.0, type="number", minimum=0, maximum=100,
            description="Gerbang DQ: minimum % (baris stg + karantina) terhadap raw per sumber",
        ),
    },
    default_args={"retries": 0},
    doc_md=__doc__,
    tags=["capstone", "ingestion", "raw", "apache-hop"],
) as dag:

    check_src09_manual = BashOperator(
        task_id="check_src09_manual",
        bash_command=(
            "{% if not params.only or 'SRC-09' in params.only.upper() %}"
            f'python "{API_INGEST}" --verify --only SRC-09'
            "{% else %}echo 'SRC-09 tidak diminta, dilewati'{% endif %}"
        ),
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
    )

    @task(task_id="plan_sources", retries=2, retry_delay=timedelta(minutes=5))
    def plan_sources() -> dict:
        """Tentukan sumber yang diproses. Hasilnya dibaca task berikutnya lewat XCom."""
        params = get_current_context()["params"]
        only = [s.strip().upper() for s in (params.get("only") or "").split(",") if s.strip()]
        force = bool(params.get("force"))

        if only or force:
            plan = {"mode": "manual", "run": True, "only": ",".join(only), "force": force}
            print(f"[plan] mode manual: {plan}")
            return plan

        proc = subprocess.run(
            [sys.executable, UPDATE_CHECK, "--json"],
            capture_output=True, text=True, timeout=600,
        )
        # Exit 0 = semua terbaru, 1 = ada pembaruan (bukan kegagalan), 2 = tak satu pun bisa diperiksa.
        if proc.returncode == 2:
            raise RuntimeError("update_check: tidak ada sumber yang berhasil diperiksa (jaringan?)")
        if proc.returncode not in (0, 1):
            raise RuntimeError(f"update_check gagal (exit {proc.returncode}): {proc.stderr[-1000:]}")
        results = json.loads(proc.stdout[proc.stdout.index("{"):])

        selected = []
        for sid, r in sorted(results.items()):
            if r.get("note"):  # tidak bisa dicek otomatis
                if params.get("refresh_uncheckable") and sid in UNCHECKABLE:
                    selected.append(sid)
                    print(f"[plan] {sid}: tidak bisa dicek, ikut (refresh_uncheckable)")
                else:
                    print(f"[plan] {sid}: tidak bisa dicek, dilewati")
            elif r.get("error"):
                print(f"[plan] {sid}: gagal diperiksa ({r['error']}), dilewati")
            elif r.get("changed") is True:
                selected.append(sid)
                print(f"[plan] {sid}: ada versi baru")
            elif r.get("changed") is None and not r.get("compared"):
                selected.append(sid)
                print(f"[plan] {sid}: belum punya baseline, ikut")
            else:
                print(f"[plan] {sid}: tidak berubah")

        plan = {"mode": "scheduled", "run": bool(selected), "only": ",".join(selected), "force": True}
        print(f"[plan] mode terjadwal: {plan}")
        return plan

    @task.short_circuit(task_id="has_work")
    def has_work(plan: dict) -> bool:
        if not plan["run"]:
            print("[plan] tidak ada sumber yang berubah; task berikutnya dilewati")
        return bool(plan["run"])

    plan_task = plan_sources()
    gate = has_work(plan_task)

    download_sources = BashOperator(
        task_id="download_sources",
        bash_command=f'{PLAN}python "{API_INGEST}" {ONLY_ARG} {FORCE_ARG}',
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=1,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(hours=2),
    )

    # retries=0: retry setelah gagal di tengah jalan akan memuat ulang tabel yang sudah masuk.
    load_raw = BashOperator(
        task_id="load_raw",
        bash_command=f'{PLAN}python "{RUN_INGESTION}" --root "{DATA_ROOT}" {ONLY_ARG}',
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=0,
        execution_timeout=timedelta(hours=2),
    )

    # update_check.py keluar dengan kode 1 bila ada pembaruan, itu normal (bukan kegagalan).
    save_update_baseline = BashOperator(
        task_id="save_update_baseline",
        bash_command=(
            f'{PLAN}python "{UPDATE_CHECK}" --save {ONLY_ARG} || [ $? -eq 1 ]'
        ),
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        execution_timeout=timedelta(minutes=15),
    )

    # Semua tahap Hop idempotent (stg: hapus batch terakhir lalu isi; vault: ON CONFLICT;
    # BV/mart: TRUNCATE + rebuild), jadi aman di-retry sekali. SLO E2E 9-14 menit total.
    hop_kwargs = dict(
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=1,
        retry_delay=timedelta(minutes=2),
        execution_timeout=timedelta(minutes=30),
    )
    run_hop_stg = BashOperator(task_id="run_hop_stg", bash_command=hop_cmd("wf_stg_master"), **hop_kwargs)

    # Hasilnya deterministik, jadi tanpa retry. Exit 1 = data tidak layak; exit 2 = error teknis.
    dq_gate = BashOperator(
        task_id="dq_gate",
        bash_command=(
            "{% if params.run_hop and params.dq_gate_mode != 'off' %}"
            f'python "{DQ_GATE}" --mode {{{{ params.dq_gate_mode }}}} '
            "--max-quarantine-pct {{ params.max_quarantine_pct }} "
            "--min-stg-pct {{ params.min_stg_pct }}"
            "{% else %}echo 'Gerbang DQ dilewati (run_hop=False atau dq_gate_mode=off)'{% endif %}"
        ),
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=0,
        execution_timeout=timedelta(minutes=10),
    )

    run_hop_vault_bv = BashOperator(
        task_id="run_hop_vault_bv", bash_command=hop_cmd("wf_vault_bv_master"), **hop_kwargs,
    )
    run_hop_mart = BashOperator(task_id="run_hop_mart", bash_command=hop_cmd("wf_mart_load"), **hop_kwargs)

    check_src09_manual >> plan_task
    (
        gate >> download_sources >> load_raw >> save_update_baseline
        >> run_hop_stg >> dq_gate >> run_hop_vault_bv >> run_hop_mart
    )
