@echo off
cd /d "%~dp0"
python -m venv venv || goto err
call venv\Scripts\activate.bat
pip install -r requirements.txt || goto err
python manage.py makemigrations store || goto err
python manage.py migrate || goto err
python manage.py seed || goto err
start http://127.0.0.1:8000
python manage.py runserver
:err
pause
