#!/usr/bin/env python3
"""Modelo DIDÁCTICO fotoeléctrico monofotónico; NO datos observados.

Usar con: python fotoelectrico.py --trabajo 2.2 --inicio 350 --fin 750 --paso 50
Sin dependencias. Constantes exactas SI. Energías máximas, no distribución electrónica.
"""
from __future__ import annotations
import argparse
import csv
import sys

H = 6.62607015e-34     # joule segundo
C = 299792458          # metro por segundo
E = 1.602176634e-19   # coulomb; J/eV por definición


def photon_energy_ev(wavelength_nm: float) -> float:
    if wavelength_nm <= 0:
        raise ValueError("La longitud de onda debe ser positiva")
    return H * C / (wavelength_nm * 1e-9) / E


def threshold_nm(work_ev: float) -> float:
    if work_ev <= 0:
        raise ValueError("La función de trabajo debe ser positiva")
    return H * C / (work_ev * E) * 1e9


def experiment(wavelength_nm: float, work_ev: float) -> dict:
    if work_ev <= 0:
        raise ValueError("La función de trabajo debe ser positiva")
    energy = photon_energy_ev(wavelength_nm)
    max_k = max(0.0, energy - work_ev)
    emitted = energy >= work_ev  # umbral ideal (en el umbral Kmax = 0)
    return {
        "longitud_nm": wavelength_nm,
        "energia_foton_eV": round(energy, 6),
        "emision_umbral_ideal": "si" if emitted else "no",
        "k_max_eV": round(max_k, 6),
        "magnitud_potencial_frenado_V": round(max_k, 6),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trabajo", type=float, default=2.2, help="Función de trabajo (eV); valor educativo, no metal identificado")
    p.add_argument("--inicio", type=int, default=350, help="Primera longitud de onda en nm")
    p.add_argument("--fin", type=int, default=750, help="Última longitud de onda en nm")
    p.add_argument("--paso", type=int, default=50, help="Incremento positivo en nm")
    p.add_argument("--csv", type=str, default="", help="Ruta de CSV opcional")
    args = p.parse_args(argv)
    if not (args.trabajo > 0 and args.inicio > 0 and args.fin >= args.inicio and args.paso > 0):
        p.error("Parámetros inválidos: trabajo/inicio/paso positivos; fin >= inicio")
    if (args.fin - args.inicio)//args.paso > 10000:
        p.error("Demasiados puntos para este ejemplo")
    rows = [experiment(float(l), args.trabajo) for l in range(args.inicio, args.fin+1, args.paso)]
    print(f"MODELO SIMULADO, NO DATOS REALES | φ={args.trabajo:.3f} eV | umbral={threshold_nm(args.trabajo):.3f} nm")
    for row in rows:
        print(f"λ={row['longitud_nm']:.0f} nm; E={row['energia_foton_eV']:.3f} eV; emite={row['emision_umbral_ideal']}; Kmax={row['k_max_eV']:.3f} eV; Vs={row['magnitud_potencial_frenado_V']:.3f} V")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader(); writer.writerows(rows)
        print(f"CSV educativo guardado: {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
