<!-- cabecera:inicio -->
<div align="center">

# 📄 Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Inicio rápido en Windows 11 (PowerShell)

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[🏅 Premios](premios/README.md) ·
[📅 Programa](programa/README.md) ·
[📖 Biografías](biografias/README.md) ·
[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ws](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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

**Clave de lectura:** cada índice generado para un premio se etiqueta como `NO INICIADO` hasta que exista el análisis completo; no hay contenidos simulados haciéndose pasar por investigación.](assets/diagramas/paginas/inicio_rapido_windows.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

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
