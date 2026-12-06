# Prototipo editable del episodio piloto

`escena_piloto.py` genera el modelo y la animación original del piloto. Es una base editable, no un generador automático de episodios. Desde la raíz del proyecto, con Blender 4.3 instalado:

```sh
mkdir -p frames
blender -b -P escena_piloto.py
```

Genera la escena Blender y una secuencia de fotogramas. Para reconstruir un MP4 silencioso, con FFmpeg:
```sh
ffmpeg -framerate 10 -pattern_type glob -i 'frames/drama_*.png' -vf 'scale=1080:1920:flags=lanczos,fps=30' -c:v libx264 -pix_fmt yuv420p -movflags +faststart episodio-piloto.mp4
```

Este render de trabajo no incluye la frase ni la música. Añádelas después de verificar las tomas contra la ficha del episodio.
