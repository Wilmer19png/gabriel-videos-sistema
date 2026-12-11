#!/bin/bash
# Formato webinar: 8K HEVC → intermedio 2160×3840 ProRes LT (los originales no se tocan) + WAV de la voz.
FF="$LOCALAPPDATA/GF-Animaciones/bin/ffmpeg.exe"
cd "/d/BANCO DE PROYECTOS/21 Studios Workstation/Gabriel Videos/02_PRODUCCION"
for f in 008_CAMARA_*/01_BRUTOS/*.MP4 009_CAMARA_*/01_BRUTOS/*.MP4 027_CAMARA_*/01_BRUTOS/*.MP4 028_CAMARA_*/01_BRUTOS/*.MP4; do
  d=$(dirname "$f"); b=$(basename "${f%.MP4}"); r=${d%/01_BRUTOS}
  "$FF" -hide_banner -loglevel error -y -i "$f" -map 0:a:0 -c:a pcm_s16le "$r/03_RECURSOS/AUDIO/${b}_VOZ_ORIGINAL.wav" && echo "AUDIO OK $b"
done
for f in 008_CAMARA_*/01_BRUTOS/*.MP4 009_CAMARA_*/01_BRUTOS/*.MP4 027_CAMARA_*/01_BRUTOS/*.MP4 028_CAMARA_*/01_BRUTOS/*.MP4; do
  d=$(dirname "$f"); b=$(basename "${f%.MP4}")
  "$FF" -hide_banner -loglevel error -y -i "$f" -map 0:v:0 -map 0:a:0 -vf "scale=2160:3840:flags=lanczos" -c:v prores_ks -profile:v 1 -pix_fmt yuv422p10le -c:a pcm_s16le "$d/2160/${b}_2160.mov" && echo "VIDEO OK $b"
done
echo TERMINADO
