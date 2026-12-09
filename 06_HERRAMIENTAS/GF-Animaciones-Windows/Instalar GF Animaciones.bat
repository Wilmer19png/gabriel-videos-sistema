@echo off
rem Instalador de GF Animaciones para Windows: abre instalar.ps1 con permiso para ejecutarse solo esta vez.
cd /d "%~dp0"
if not exist "%~dp0datos\instalar.ps1" (
  echo.
  echo No encuentro la carpeta "datos" junto a este archivo.
  echo Primero descomprime el .zip: clic derecho en el .zip, "Extraer todo", y abre este archivo desde la carpeta extraida.
  echo.
  pause
  exit /b 1
)
rem Windows no acepta rutas de mas de 260 letras: si la carpeta esta muy adentro, los sonidos no caben
set "AQUI=%~dp0"
if not "%AQUI:~60,1%"=="" (
  echo.
  echo La carpeta del instalador esta demasiado adentro y algunos archivos no caben.
  echo Mueve la carpeta extraida a Descargas o a C:\ y vuelve a abrir este archivo.
  echo.
  pause
  exit /b 1
)
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "%~dp0datos\instalar.ps1"
set "E=%errorlevel%"
if not "%E%"=="0" if not "%E%"=="2" (
  echo.
  echo El instalador se ha cerrado con un error. Haz una captura de esta ventana y enviala.
  pause
)
