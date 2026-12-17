#!/usr/bin/env python3
"""Ejecutor local de la CLI sin instalar paquetes; recomendado offline."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from nobel_program.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
