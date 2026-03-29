import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from blog.models import User, Task, Post, Comment

#Завдання 1,3. Урок 4
#create users

#User.objects.create(name='Payl', email='payl.smith@gmail.com', role='admin')
#User.objects.create(name='Payl1', email='payl1.smith@gmail.com', role='user')
#User.objects.create(name='Payl2', email='payl2.smith@gmail.com', role='admin')

#change name user

#payl = User.objects.get(id=1)
#payl.name = 'Papa'
#payl.save()

#delete user

#payl1 = User.objects.get(id=2)
#payl1.delete()

#Завдання 3. Урок 4
#Create Task and assign to user

payl2 = User.objects.get(id=3)
task = Task.objects.create(
    title = 'Finish Django project',
    description = 'Complete the Django project by the end of the week.',
    status = 'in_progress',
    owner = payl2
)
print("Task created:", task)


post = Post.objects.create(
    title = 'My First Post',
    content = 'Hello World!'
)
print("Post created:", post)

user = User.objects.get(id=1)

comment = Comment.objects.create(
    text = 'Great post',
    post = post,
    author = user
)

print("Comment created:", comment)

comments = post.comments.all()

for c in comments:
    print(c.author.name, ":", c.text)
