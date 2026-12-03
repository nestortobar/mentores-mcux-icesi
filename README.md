# Mentores de la Maestría en UX, Universidad Icesi

Landing page de los mentores de la Maestría en Creación de Experiencias Digitales UX. El resultado es un único archivo, `docs/index.html`, con fuentes, logo, fotos y banderas incluidos.

## Estructura

| Ruta | Contenido |
|---|---|
| `data/mentores.json` | Perfiles. El orden del archivo es el orden en la página |
| `data/config.json` | WhatsApp, mensaje, enlace del programa, director, países, mosaico de portada y organizaciones |
| `assets/fotos/` | Una foto por mentor, nombrada con su `slug` |
| `assets/hero.webp` | Imagen de portada en duotono |
| `assets/logo-icesi-negativo.svg` | Logo institucional |
| `assets/logos/` | Marcas de la franja de trayectoria, en un solo tono |
| `src/build.py` | Genera la página. Los textos de las secciones están aquí |
| `src/style.css`, `src/app.js` | Estilos e interacción |
| `docs/index.html` | Página generada y publicable |

## Generar la página

Requiere Python 3 y Node.js.

```bash
npm install
npm run build
```

En Windows, si `python3` no existe, ejecuta `python src/build.py`.

No edites `docs/index.html` a mano: se sobrescribe en cada generación.

## Cambios frecuentes

- **WhatsApp:** campo `whatsapp` en `data/config.json`, con indicativo y sin `+` ni espacios (formato colombiano de 12 dígitos).
- **Foto:** reemplaza `assets/fotos/<slug>.jpg`. Vertical 4:5 (640x800), ojos cerca del 38 % desde arriba.
- **Mentor nuevo:** agrega su bloque en `data/mentores.json` y su foto. Si su país es nuevo, súmalo en `paises` con su código ISO de dos letras.
- **Quitar un mentor:** bórralo también de `mosaico_portada` si aparece ahí.
- **Director:** el `slug` indicado en `director` siempre queda de último.

El número de mentores y de países se calcula solo.

- **Marcas:** la franja muestra solo las organizaciones de `organizaciones` que tienen su archivo `assets/logos/<logo>.svg`. El SVG necesita `viewBox` ajustado al dibujo; `escala` corrige su tamaño visual. Los logos son marcas de sus titulares.

## Publicar con GitHub Pages

1. Crea un repositorio vacío en GitHub.
2. Desde esta carpeta:

```bash
git init
git add .
git commit -m "Landing de mentores MCUX"
git branch -M main
git remote add origin https://github.com/USUARIO/REPOSITORIO.git
git push -u origin main
```

3. En el repositorio: **Settings > Pages > Deploy from a branch**, rama `main`, carpeta `/docs`.

Con el plan gratuito de GitHub, Pages requiere que el repositorio sea público.

## Estilo

- Son **mentores**, no profesores.
- Azul `#5454e9`, amarillo `#e4eb60`, Plus Jakarta Sans.
- Tarjetas y botones sin bordes redondeados.
- Banderas en SVG, sin emojis.

## Antes de hacerlo público

El repositorio contiene fotos y datos profesionales de personas reales, el logo de la universidad y una imagen de portada. Confirma la autorización de los mentores, el uso de la marca y los derechos de la imagen. No se incluye licencia de código abierto.

Dependencias: Plus Jakarta Sans (OFL-1.1), Phosphor Icons (MIT), country-flag-icons (MIT).
