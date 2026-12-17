# Portal estático

El sitio web se genera en `dist/sitio/` (no se versiona) con:

```bash
python scripts/nobel.py build-site
```

Incluye portada con diagramas, catálogo buscable y una página por año. El flujo `.github/workflows/pages.yml` lo publica en GitHub Pages en cada push a `main`. No usa npm ni JavaScript remoto.

`demo.html` es una página de demostración anterior, conservada solo como referencia.
