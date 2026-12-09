# Normaliza un bruto HDR del iPhone (HLG/BT.2020 + Dolby Vision) a SDR Rec.709 para After y Premiere.
# Uso: & .\06_HERRAMIENTAS\scripts\normalizar_hdr.ps1 <ruta\al\bruto.MOV>
# Crea  01_BRUTOS\NORMALIZADO\<nombre>_SDR709.mov   (ProRes 422, misma resolución, 59,94 CFR)
#       01_BRUTOS\PROXIES\<nombre>_PROXY_SDR709.mov (ProRes Proxy 1080x1920)
# Look aprobado en el 056 (2026-12-07): tonemap Hable, gamma 1.12, saturación 1.08.
param([Parameter(Mandatory=$true)][string]$Bruto)
$bin = "$env:LOCALAPPDATA\GF-Animaciones\bin"
$f = Get-Item $Bruto
$trc = & "$bin\ffprobe.exe" -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 $f.FullName
if ($trc -notin @('arib-std-b67','smpte2084')) { Write-Host "No es HDR ($trc): no hace falta normalizar."; exit 0 }
$base = $f.DirectoryName
New-Item -ItemType Directory -Force "$base\NORMALIZADO","$base\PROXIES" | Out-Null
$npl = if ($trc -eq 'smpte2084') { 100 } else { 203 }
$fc = "[0:v]zscale=t=linear:npl=$npl,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv444p10le,eq=gamma=1.12:saturation=1.08,format=yuv422p10le,split=2[m][p];[p]scale=1080:1920:flags=bicubic[px]"
$tag = @('-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv')
& "$bin\ffmpeg.exe" -v error -stats -y -i $f.FullName -filter_complex $fc `
  -map "[m]" -map 0:a:0 -c:v prores_ks -profile:v 2 @tag -fps_mode cfr -r 60000/1001 -c:a pcm_s16le "$base\NORMALIZADO\$($f.BaseName)_SDR709.mov" `
  -map "[px]" -map 0:a:0 -c:v prores_ks -profile:v 0 @tag -fps_mode cfr -r 60000/1001 -c:a pcm_s16le "$base\PROXIES\$($f.BaseName)_PROXY_SDR709.mov"
exit $LASTEXITCODE
