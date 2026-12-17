#!/usr/bin/env python3
"""Genera casillas históricas pendientes, sin fingir haber importado la API."""
import csv
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from nobel_program.catalog import coverage

outfile = ROOT / "data/catalog/cobertura.csv"
rows = coverage({"premios": []}, end_year=2026)
with outfile.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["anio", "categoria", "id", "estado", "expediente", "fuente"])
    writer.writeheader(); writer.writerows(rows)
print(f"Cobertura vacía (metadatos sin premios adjudicados): {len(rows)} casillas -> {outfile}")
