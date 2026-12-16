# Table Tennis Fantasy · Android

App Android de [Table Tennis Fantasy](https://juanfm90.github.io/ttfantasy/). Es un envoltorio [Capacitor](https://capacitorjs.com) que abre la web en pantalla completa: lo que cambias en la web llega a la app sin reinstalar. La web vive en el repositorio `ttfantasy`.

## Conseguir el APK
1. Pestaña **Actions** de este repo → **Compilar APK** → último run → **Artifacts** → `ttfantasy-apk` (un .zip con `app-debug.apk`).
2. Pásalo al móvil e instálalo (Ajustes: permitir instalar desde esta fuente). Es un APK de pruebas firmado con la clave de depuración.
3. Compila solo en cada push a `main`/`capacitor`, o a mano con **Run workflow**.

## Estructura
- `capacitor.config.json`: nombre, id (`com.juanfm90.ttfantasy`) y la URL de la web.
- `www/`: página mínima de carga y de «sin conexión» (`error.html`).
- `android/`: proyecto Android generado por Capacitor.
- `scripts/hacer_iconos.py`: regenera icono de lanzador y pantalla de carga (`pip install pillow`).

## Para Google Play más adelante
Hará falta firmar con una clave propia (release, `.aab`), política de privacidad, capturas y la cuenta de desarrollador (25 $ una vez).
