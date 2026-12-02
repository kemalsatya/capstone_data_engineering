"""Ingestion otomatis ke schema raw (SRC-01..SRC-12).

Alur:
  check_src09_manual -> download_sources -> load_raw

* check_src09_manual : memastikan file SRC-09 (unduhan manual Komdigi) sudah ada.
* download_sources   : workspace/python/ingestion/api_ingest.py (unduh sumber via API).
* load_raw           : workspace/python/run_ingestion.py (COPY ke raw.src_*).

Parameter saat Trigger manual:
* only  : daftar sumber dipisah koma, mis. "SRC-07,SRC-08". Kosong = semua.
* force : True = unduh ulang walau file sudah ada.

Catatan: setiap run load_raw menambahkan batch BARU ke raw.* (data lama tidak dihapus).
Karena itu load_raw sengaja tanpa retry otomatis.
"""
import pendulum
from datetime import timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG, Param

WS = "/opt/lab/workspace"
API_INGEST = f"{WS}/python/ingestion/api_ingest.py"
RUN_INGESTION = f"{WS}/python/run_ingestion.py"
DATA_ROOT = f"{WS}/data/Sumber Data"

# Jadwal: tanggal 1 tiap bulan pukul 02:00 WIB. Ganti ke None untuk trigger manual saja,
# mis. "0 2 * * 1" untuk tiap Senin 02:00.
SCHEDULE = "0 2 1 * *"
TZ = pendulum.timezone("Asia/Jakarta")

ONLY_ARG = '{% if params.only %}--only "{{ params.only }}"{% endif %}'
FORCE_ARG = "{% if params.force %}--force{% endif %}"

with DAG(
    dag_id="capstone_raw_ingestion",
    description="Download sumber data (API) lalu muat ke raw.src_*",
    start_date=pendulum.datetime(2026, 12, 1, tz=TZ),
    schedule=SCHEDULE,
    catchup=False,
    max_active_runs=1,
    params={
        "only": Param("", type="string", description="Mis. SRC-07,SRC-08. Kosong = semua sumber"),
        "force": Param(False, type="boolean", description="Unduh ulang walau file sudah ada"),
    },
    default_args={"retries": 0},
    doc_md=__doc__,
    tags=["capstone", "ingestion", "raw"],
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

    download_sources = BashOperator(
        task_id="download_sources",
        bash_command=f'python "{API_INGEST}" {ONLY_ARG} {FORCE_ARG}',
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=1,
        retry_delay=timedelta(minutes=5),
        execution_timeout=timedelta(hours=2),
    )

    # retries=0: retry setelah gagal di tengah jalan akan memuat ulang tabel yang sudah masuk.
    load_raw = BashOperator(
        task_id="load_raw",
        bash_command=f'python "{RUN_INGESTION}" --root "{DATA_ROOT}" {ONLY_ARG}',
        append_env=True,
        env={"PYTHONUNBUFFERED": "1"},
        retries=0,
        execution_timeout=timedelta(hours=2),
    )

    check_src09_manual >> download_sources >> load_raw
