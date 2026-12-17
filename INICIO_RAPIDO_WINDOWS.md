# Inicio rápido en Windows 11 (PowerShell)

1. Descomprime el ZIP. Abre PowerShell en la carpeta `nobel-knowledge-program`.
2. Comprueba Python 3.11 o posterior: `py --version`.
3. **Empezar a estudiar sin programar:** abre `premios\fisica\1921\einstein\README.md` en VS Code o un visor Markdown. Las 20 unidades se pueden estudiar sin ejecutar código.
4. **Demostración HTML sin conexión:** abre `site\demo.html` en Edge o Chrome (contiene **4 premios de ejemplo**, no el catálogo completo).
5. **Probar el CLI sin instalar paquetes:**

```powershell
py scripts\nobel.py import-fixture
py scripts\nobel.py search Einstein
py premios\fisica\1921\einstein\laboratorios\fotoelectrico.py
```

6. **Descargar el catálogo de verdad (necesita Internet):**

```powershell
py scripts\nobel.py sync
py scripts\nobel.py scaffold
Start-Process site\catalogo.html
```

7. **Pruebas locales sin instalar dependencias:**

```powershell
$env:PYTHONPATH='src'
py -m unittest discover -s tests -v
py scripts\auditar_curriculo.py
```

Si ya utilizas `uv`, también puedes hacer `uv run --no-project python scripts/nobel.py sync` y evitar la instalación del paquete en modo proyecto. `uv sync` requiere resolver el backend `setuptools` en su primera instalación.

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.
