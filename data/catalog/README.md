<!-- cabecera:inicio -->
<div align="center">

# 📄 Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Catálogo y cobertura

**Nobel Knowledge Program · 688 ediciones · 1,028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[🏅 Premios](../../premios/README.md) ·
[📅 Programa](../../programa/README.md) ·
[📖 Biografías](../../biografias/README.md) ·
[👋 Empieza aquí](../../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: ](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.](../../assets/diagramas/paginas/data--catalog--readme.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

Este directorio incluye la matriz `cobertura.csv` para 1901–2026 (688 casillas teóricas año-categoría). Antes de 1969 no se consideran casillas de Ciencias Económicas. Una casilla con `sin_registro_verificado` **NO** significa que no haya habido Premio Nobel: significa que todavía no se incorporó su registro oficial a los datos locales.

`catalogo.json` no está incluido en el paquete inicial porque el entorno de generación no pudo establecer conexión directa con `api.nobelprize.org`. Se obtiene ejecutando `uv run nobel sync` con conexión a Internet. El comando crea el catálogo, actualiza la matriz y produce `site/catalogo.html`.

El comando `uv run nobel import-fixture` usa **solo cuatro premios didácticos**. Puede servir para probar la herramienta sin internet, pero nunca constituye el catálogo oficial ni sustituye el historial completo.

La unidad básica es el **premio otorgado** (año-categoría), que puede tener varias **asignaciones** a personas/organizaciones. Los laureados se identifican por ID, incluso si han recibido varios Nobel. No se automatiza la etiqueta «premio no concedido» a partir de una ausencia de datos.

Para generar índices en cada año/categoría **tras la sincronización oficial**, ejecutar `uv run nobel scaffold`. Los índices son solo metadatos y tienen estado `NO INICIADO`; las unidades académicas se investigan por separado.
