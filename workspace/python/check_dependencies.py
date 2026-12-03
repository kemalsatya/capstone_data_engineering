#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_dependencies.py - Periksa paket Python yang dibutuhkan workspace/python.

Memindai kebutuhan impor dari modul ingestion/profiling lalu melaporkan paket mana
yang sudah terpasang, mana yang hilang, dan mana yang opsional (hanya dibutuhkan
untuk sebagian sumber atau fitur).

Contoh penggunaan:
  python check_dependencies.py            # ringkasan + status tiap paket
  python check_dependencies.py --quiet    # hanya tampilkan yang bermasalah
  python check_dependencies.py --json     # keluaran mesin (untuk CI)
  python check_dependencies.py --install  # pasang semua paket wajib yang hilang

Exit code 0 = tidak ada penghambat; 1 = ada paket wajib hilang atau kelompok
alternatif (mis. duckdb/pyarrow untuk SRC-06) tidak terpenuhi.
"""
import argparse
import importlib.metadata as metadata
import importlib.util
import json
import subprocess
import sys

# level: "required"  -> wajib: api_ingest.py (semua sumber) + loaders.py/run_ingestion.py
#        "optional"  -> hanya untuk fitur/langkah lain (disebut di kolom used_by)
PACKAGES = [
    {"pip": "pandas", "import": "pandas", "level": "required",
     "used_by": "api_ingest.py, profile_sources.py, loaders.py"},
    {"pip": "requests", "import": "requests", "level": "required",
     "used_by": "api_ingest.py"},
    {"pip": "python-dotenv", "import": "dotenv", "level": "required",
     "used_by": "api_ingest.py (membaca .env)"},
    {"pip": "openpyxl", "import": "openpyxl", "level": "required",
     "used_by": "SRC-02 XLSX, profile_sources.py (read_excel)"},
    {"pip": "kaggle", "import": "kaggle", "level": "required",
     "used_by": "SRC-02, SRC-03 (Kaggle API)"},
    {"pip": "psycopg2-binary", "import": "psycopg2", "level": "required",
     "used_by": "loaders.py, run_ingestion.py (COPY ke PostgreSQL)"},
    {"pip": "duckdb", "import": "duckdb", "level": "optional",
     "used_by": "SRC-06 (filter Parquet cepat)"},
    {"pip": "pyarrow", "import": "pyarrow", "level": "optional",
     "used_by": "SRC-06 (cadangan filter Parquet) - lihat kelompok alternatif"},
    {"pip": "shapely", "import": "shapely", "level": "optional",
     "used_by": "profile_sources.py --spatial"},
    {"pip": "psycopg", "import": "psycopg", "level": "optional",
     "used_by": "extract_sales.py"},
    {"pip": "sqlalchemy", "import": "sqlalchemy", "level": "optional",
     "used_by": "contoh koneksi DB di workbench"},
]

# Kelompok paket alternatif: minimal satu harus terpasang agar fitur berjalan.
# Entri pertama dipakai `--install` sebagai pilihan default saat kelompok belum terpenuhi.
ALTERNATIVES = [
    {"name": "filter Parquet SRC-06", "imports": ["duckdb", "pyarrow"]},
]


def installed_version(pip_name: str):
    """Versi paket dari metadata distribusi, atau None bila tidak terpasang."""
    for dist in (pip_name, pip_name.replace("-", "_")):
        try:
            return metadata.version(dist)
        except metadata.PackageNotFoundError:
            continue
    return None


def is_importable(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def scan() -> list[dict]:
    results = []
    for pkg in PACKAGES:
        available = is_importable(pkg["import"])
        results.append({
            **pkg,
            "available": available,
            "version": installed_version(pkg["pip"]) if available else None,
        })
    return results


def alternative_status(results: list[dict]) -> list[dict]:
    by_import = {r["import"]: r for r in results}
    out = []
    for group in ALTERNATIVES:
        choices = [by_import[i] for i in group["imports"] if i in by_import]
        satisfied = any(c["available"] for c in choices)
        out.append({
            "name": group["name"],
            "imports": group["imports"],
            "satisfied": satisfied,
            "missing_all": [c["pip"] for c in choices if not c["available"]],
        })
    return out


def missing_required(results: list[dict]) -> list[dict]:
    return [r for r in results if r["level"] == "required" and not r["available"]]


def blockers(results: list[dict], alts: list[dict]) -> list[str]:
    """Nama paket/kelompok yang membuat `api_ingest.py` gagal untuk sebagian sumber."""
    out = [r["pip"] for r in missing_required(results)]
    out += [a["name"] for a in alts if not a["satisfied"]]
    return out


def print_table(results: list[dict], alts: list[dict], quiet: bool) -> None:
    show = [r for r in results if not quiet or not r["available"]]

    if show:
        print(f"{'paket':18} {'status':>10} {'versi':>10}  keterangan")
        print("-" * 78)
        for r in sorted(show, key=lambda x: (x["available"], x["pip"])):
            status = "OK" if r["available"] else "MISSING"
            version = r["version"] or "-"
            level = "wajib" if r["level"] == "required" else "opsional"
            print(f"{r['pip']:18} {status:>10} {version:>10}  [{level}] {r['used_by']}")

    print()
    print("Kelompok alternatif:")
    for alt in alts:
        flag = "OK" if alt["satisfied"] else "MISSING"
        detail = "" if alt["satisfied"] else f" (butuh salah satu: {', '.join(alt['imports'])})"
        print(f"  {alt['name']:24} {flag}{detail}")


def build_install_hint(results: list[dict], alts: list[dict]) -> list[str]:
    """Perintah pip untuk paket wajib yang hilang + peringatan kelompok alternatif."""
    hints = []
    missing = [r["pip"] for r in missing_required(results)]
    if missing:
        hints.append("python -m pip install " + " ".join(missing))
    for alt in alts:
        if not alt["satisfied"]:
            hints.append(
                "# " + alt["name"] + ": python -m pip install " + " ".join(alt["imports"])
            )
    return hints


def pip_install(packages: list[str]) -> bool:
    """Pasang paket lewat pip milik interpreter ini; True bila pip sukses."""
    cmd = [sys.executable, "-m", "pip", "install", *packages]
    print("\nMenjalankan: " + " ".join(cmd), flush=True)
    return subprocess.call(cmd) == 0


def run_install(results: list[dict], alts: list[dict]) -> int:
    """Pasang semua paket wajib yang hilang, lalu pindai ulang dan laporkan sisa masalah."""
    missing = [r["pip"] for r in missing_required(results)]
    if not missing:
        print("Tidak ada paket wajib yang hilang; tidak ada yang dipasang.")
    elif not pip_install(missing):
        print("\n[GAGAL] pip tidak berhasil memasang paket wajib. Lihat keluaran di atas.")
        return 1

    print("\n=== PINDAI ULANG ===")
    results = scan()
    alts = alternative_status(results)
    print_table(results, alts, quiet=False)

    still_missing = [r["pip"] for r in missing_required(results)]
    remaining = blockers(results, alts)
    print()
    if still_missing:
        print(f"Paket wajib masih hilang: {', '.join(still_missing)}")
    else:
        print("Semua paket wajib terpasang.")
    for alt in alts:
        if not alt["satisfied"]:
            print(
                f"Catatan: {alt['name']} masih butuh salah satu -> "
                f"python -m pip install {' '.join(alt['imports'])}"
            )
    return 1 if remaining else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Cek paket Python yang dibutuhkan workspace/python.")
    ap.add_argument("--quiet", action="store_true", help="Hanya tampilkan paket yang belum terpasang")
    ap.add_argument("--json", action="store_true", help="Keluarkan hasil sebagai JSON")
    ap.add_argument("--install", action="store_true",
                    help="Pasang semua paket wajib yang hilang via pip, lalu pindai ulang")
    args = ap.parse_args()

    results = scan()
    alts = alternative_status(results)

    if args.install:
        return run_install(results, alts)

    missing = blockers(results, alts)

    if args.json:
        print(json.dumps({
            "python": sys.version.split()[0],
            "packages": results,
            "alternatives": alts,
            "missing_required": [r["pip"] for r in missing_required(results)],
            "blockers": missing,
        }, indent=2, ensure_ascii=False))
    else:
        print(f"Python {sys.version.split()[0]}")
        print()
        print_table(results, alts, args.quiet)
        print()
        if missing:
            print(f"Penghambat ingest: {len(missing)} -> {', '.join(missing)}")
        else:
            print("Semua paket wajib tersedia; api_ingest.py dapat berjalan penuh.")
        hints = build_install_hint(results, alts)
        if hints and not args.quiet:
            print()
            print("Perintah pemasangan:")
            for h in hints:
                print("  " + h)

    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
