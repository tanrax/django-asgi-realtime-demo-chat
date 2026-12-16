#!/bin/sh
set -e

python manage.py migrate --noinput

python manage.py shell -c "
from django.contrib.auth.models import User
for name in ('ana', 'bob', 'eva'):
    if not User.objects.filter(username=name).exists():
        User.objects.create_user(name, password='chat1234')
"

exec python manage.py runserver 0.0.0.0:8000
