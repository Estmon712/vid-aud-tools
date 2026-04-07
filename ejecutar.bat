@echo off
echo ========================================
echo  Convertidor de Audio ^<-^> Video
echo ========================================
echo.
echo Instalando dependencias...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo ========================================
echo  Iniciando aplicacion...
echo ========================================
echo.
python converter_app.py
pause
