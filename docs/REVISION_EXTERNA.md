<!-- cabecera:inicio -->
<div align="center">

# 🔍 Revisión externa: cómo pedirla y qué significa

**Nobel Knowledge Program · 688 ediciones · 1 028 galardonados · 6 disciplinas**

[![Versión](https://img.shields.io/badge/versión-0.3.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Ediciones](https://img.shields.io/badge/ediciones-688-7c5cff?style=flat-square)](../premios/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[🏅 Premios](../premios/README.md) ·
[📅 Programa](../programa/README.md) ·
[📖 Biografías](../biografias/README.md) ·
[👋 Empieza aquí](../docs/EMPIEZA-AQUI.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Revisión externa: cómo pedirla y qué significa](../assets/diagramas/paginas/docs--revision_externa.svg)

**Cómo leer el diagrama:** muestra, en orden, las secciones de esta página; sirve para decidir por dónde empezar.
<!-- figura:fin -->

## Qué se afirma hoy y qué no

Todo el contenido desarrollado (biografías y expedientes) está **«desarrollado, pendiente de revisión externa»**. Eso quiere decir:

- Cumple la estructura: 20 unidades, fuentes declaradas, tres fechas, límites y ejercicios (lo comprueba `python scripts/nobel.py check`).
- **No** ha sido leído por un especialista de la disciplina. Quien lo redactó trabajó con las fuentes que pudo abrir (a menudo secundarias, porque la web oficial de la Fundación Nobel bloquea la consulta automática) y marcó con `⚠️ pendiente de verificación` lo que no pudo confirmar.
- Una persona o un asistente **no puede darse a sí mismo** la revisión externa: por eso el estado «revisado» no se usa hasta que alguien ajeno firme (ver `AGENTS.md`).

## Cartera de trabajo

[`PENDIENTES.md`](PENDIENTES.md) se genera con `nobel build-recursos` y cuenta las marcas `⚠️` por biografía y expediente. Es la lista de tareas de quien revise: cada marca es un dato concreto que confirmar o corregir. Además, cada `material_integral.md` lista al final los puntos pendientes de su expediente.

## Protocolo para quien revise

1. Elige un galardonado de la cartera y lee su biografía y su expediente (`material_integral.md` los reúne).
2. Confirma o corrige cada marca `⚠️` con una **fuente citable** (artículo, archivo, discurso Nobel, biografía académica). Quita la marca solo si la fuente respalda la frase.
3. Comprueba que los cálculos y datos numéricos coinciden con las fuentes y que no hay citas o anécdotas sin respaldo.
4. Revisa la atribución y las controversias: ¿se presentan las interpretaciones en conflicto con equilibrio?
5. Abre una incidencia o una solicitud de cambio con la plantilla del repositorio indicando: galardonado, archivos, fuentes consultadas y tu afiliación o experiencia (opcional).
6. Cuando una persona especialista haya revisado un expediente, se anota en su README con nombre o iniciales, fecha y alcance de la revisión; solo entonces ese expediente puede llamarse **revisado**.

## Lo que se puede automatizar y lo que no

- Automatizable (ya hecho): estructura, enlaces, longitud de las biografías, consistencia de cifras, recopilación de pendientes.
- No automatizable: juzgar si una interpretación histórica o científica es correcta. Eso requiere criterio experto y es el sentido de esta revisión.
