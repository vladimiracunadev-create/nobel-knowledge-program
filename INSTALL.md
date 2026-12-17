# 🛠️ Instalación

[🏠 Inicio](README.md) · [🪟 Windows](INICIO_RAPIDO_WINDOWS.md) · [🛟 Ayuda](SUPPORT.md)

**Para estudiar no necesitas instalar nada**: abre el [sitio](https://vladimiracunadev-create.github.io/nobel-knowledge-program/) o navega las carpetas en GitHub.

## Para ejecutar las herramientas (opcional)

Requisitos: Python 3.11 o superior. No hay dependencias externas.

```bash
git clone https://github.com/vladimiracunadev-create/nobel-knowledge-program.git
cd nobel-knowledge-program
python scripts/nobel.py stats        # resumen del catálogo
python scripts/nobel.py build-all    # carpetas + programa + diagramas + sitio
python scripts/nobel.py check        # valida estructura y enlaces
```

Con `uv`: `uv sync` y luego `uv run nobel <comando>`. Para actualizar el catálogo desde la fuente oficial (requiere internet): `python scripts/nobel.py sync`.

## Pruebas

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```
