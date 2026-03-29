import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from blog.models import User, Task

#create users

#User.objects.create(name='Payl', email='payl.smith@gmail.com', role='admin')
#User.objects.create(name='Payl1', email='payl1.smith@gmail.com', role='user')
#User.objects.create(name='Payl2', email='payl2.smith@gmail.com', role='admin')

#change name user

payl = User.objects.get(id=1)
payl.name = 'Papa'
payl.save()

#delete user

payl1 = User.objects.get(id=2)
payl1.delete()


#створіть задачу і назначите якомусь юзеру