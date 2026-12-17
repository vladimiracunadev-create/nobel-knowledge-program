# 🏅 Premios Nobel 1901–2026

[🏠 Inicio](../README.md) · [📅 Programa](../programa/README.md) · [🗓️ Años](../programa/anios/README.md)

![Matriz histórica](../assets/diagramas/matriz-cobertura.svg)

Una carpeta por disciplina → una por año → una por galardonado:

```text
premios/
└── fisica/
    └── 1903/
        ├── README.md          ← ficha oficial del premio
        ├── marie-curie/       ← espacio del galardonado (mapa de 20 unidades)
        ├── pierre-curie/
        └── henri-becquerel/
```

| Disciplina | Carpeta |
|---|---|
| ⚛️ Física | [`fisica/`](fisica/README.md) |
| 🧪 Química | [`quimica/`](quimica/README.md) |
| 🧬 Fisiología o Medicina | [`medicina/`](medicina/README.md) |
| 📖 Literatura | [`literatura/`](literatura/README.md) |
| 🕊️ Paz | [`paz/`](paz/README.md) |
| 📈 Ciencias Económicas (desde 1969) | [`economia/`](economia/README.md) |

Estados: ✅ desarrollado (20 unidades) · ⬜ andamiaje listo · ⚪ sin galardonados en el registro oficial.

Las carpetas se generan con `python scripts/nobel.py scaffold` y **nunca** sobrescriben lo escrito a mano.
