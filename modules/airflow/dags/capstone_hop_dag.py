"""Capstone: Airflow -> Apache Hop CLI (jalankan ulang tahap Hop tanpa ingestion).

Trigger manual. Parameter `workflow` memilih workflow di workspace/hop-project/workflows/.
Default `wf_capstone_e2e_master` (Staging+DQ -> Raw Vault -> Business Vault -> Mart).
Pilih workflow lain untuk memulihkan satu tahap, mis. `wf_mart_load` bila hanya mart yang gagal.

Dipakai juga untuk memulihkan tahap Hop setelah `capstone_raw_ingestion` gagal di salah satu task
`run_hop_*` (raw sudah termuat, jadi tidak perlu menjalankan ingestion lagi).

Catatan: DAG ini TIDAK menjalankan gerbang DQ (`dq_gate`). Gerbang hanya ada di
`capstone_raw_ingestion`, di antara staging dan vault. Memilih `wf_capstone_e2e_master` di sini
melewati gerbang tersebut.

Koneksi `lab-postgres` sudah tersedia di metadata project (workspace/hop-project/metadata/rdbms);
password dikirim lewat -s LAB_DB_PASSWORD dari environment container Airflow.
"""
from datetime import datetime, timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG, Param

WORKFLOWS = [
    "wf_capstone_e2e_master",
    "wf_stg_master",
    "wf_vault_bv_master",
    "wf_vault_load",
    "wf_bv_load",
    "wf_mart_load",
]

HOP_CMD = (
    "cd /opt/hop && ./hop-run.sh -j capstone-local -e docker-local -r local "
    "-s LAB_DB_PASSWORD=$LAB_DB_PASSWORD "
    "-f /opt/lab/workspace/hop-project/workflows/{{ params.workflow }}.hwf"
)

with DAG(
    dag_id="capstone_hop_sample",
    description="Jalankan workflow Apache Hop capstone (default: E2E master)",
    start_date=datetime(2026, 10, 1),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    params={
        "workflow": Param(
            "wf_capstone_e2e_master", type="string", enum=WORKFLOWS,
            description="Workflow Hop yang dijalankan",
        ),
    },
    default_args={"retries": 1, "retry_delay": timedelta(minutes=1)},
    doc_md=__doc__,
    tags=["capstone", "apache-hop"],
) as dag:
    run_hop = BashOperator(
        task_id="run_hop_workflow",
        bash_command=HOP_CMD,
        append_env=True,
        execution_timeout=timedelta(minutes=30),
    )
    verify = BashOperator(
        task_id="report_completion",
        bash_command='echo "Airflow task and Hop CLI finished: {{ params.workflow }}"',
    )
    run_hop >> verify
