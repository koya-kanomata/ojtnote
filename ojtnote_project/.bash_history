cd /var/www/ojtnote_project/
ll
cd ..
exit
cd /var/www/
ll
source myenv/bin/activate
pip install --upgrade pip wheel
ll
exit
cd /var/www/
source myenv/bin/activate
pip install --upgrade pip wheel
pip install -r requirements.txt gunicorn
ll
cd myenv/
ll
cd ..
ll
cd ojtnote_project/
ll
cd ojtnote
ll
cd ..
ll
pip install gunicorn
ll
cd ojtnote_project/
ll
cd ojtnote
ll
tee .env >/dev/null <<'EOF' 
DJANGO_SETTINGS_MODULE=myproj.settings
SECRET_KEY=あなたの本番シークレット
DEBUG=False
ALLOWED_HOSTS=example.com,127.0.0.1
DATABASE_URL=postgres://user:pass@localhost:5432/myproj
TIME_ZONE=Asia/Tokyo
STATIC_ROOT=/srv/myproj/static
MEDIA_ROOT=/srv/myproj/media
EOF

vi .env
vi /etc/systemd/system/gunicorn-ojtnote.service
exit
gunicorn ojtnote_project.wsgi --bind=0.0.0.0:8000
cd /var/www
ll
source myenv/bin/activate
 gunicorn ojtnote_project.wsgi --bind=0.0.0.0:8000
cd ojtnote_project/
 gunicorn ojtnote_project.wsgi --bind=0.0.0.0:8000
exit
cd /var/www/
ll
source myenv/bin/activate
cd ojtnote_project/
ll
cd /var/www/ojtnote_project/
ll
cd ojtnote_project/
gunicorn ojtnote_project.wsgi --bind=0.0.0.0:8000
ll
cd ..
gunicorn ojtnote_project.wsgi --bind=0.0.0.0:8000
ll
cd ojtnote_project/
ll
vi settings.py 
pip install python-dotenv
pip install django-environ
ll
cd ..
cd ojtnote
ll
vi .env 
ll
cd ..
cd ojtnote_project/
ll
vi settings.py 
vi ../ojtnote/.env
vi settings.py 
cd ..
ll
cd ojtnote
ll
mv .env ../
ll
cd ..
ll -a
exit
