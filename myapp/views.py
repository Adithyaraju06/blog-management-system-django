from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .models import *
from django.contrib.auth import authenticate, login

# Create your views here.
def home(request):
    return render(request, 'index.html')


def login_view(request):

   if request.method == "POST":

       username = request.POST['username']
       password = request.POST['password']

       u= authenticate(request, username=username, password=password)
       request.session['user_id'] = u.id

       if u is not None:

           login(request, u)

           if u.is_superuser:
               return redirect('adminhome')

           else:
               return redirect('userhome')

   return render(request,'login.html')



def register_view(request):

   if request.method == "POST":

       name = request.POST['name']
       email = request.POST['email']
       phone = request.POST['phone']
       place = request.POST['place']
       username = request.POST['username']
       password = request.POST['password']

       user = User.objects.create_user(
           username=username,
           password=password,
           email=email
       )

       UserProfile.objects.create(
           USER=user,
           name=name,
           email=email,
           phone=phone,
           place=place
       )

       return redirect('login_view')

   return render(request,'register.html')

def userhome(request):
    return render(request, 'userhome.html')
def adminhome(request):
    return render(request, 'adminhome.html')

def view_users(request):

   users = UserProfile.objects.all()

   return render(request,'view_users.html',{'users':users})

def add_blog(request):

   if request.method == "POST":

       title = request.POST['title']
       content = request.POST['content']
       image = request.FILES['image']

       Blog.objects.create(
           USER=request.user,
           title=title,
           content=content,
           image=image
       )

       return redirect('userhome')

   return render(request,'add_blog.html')


def my_blogs(request):

   blogs = Blog.objects.filter(USER=request.user)

   return render(request,'my_blogs.html',{'blogs':blogs})

def edit_blog(request, blog_id):

   blog = Blog.objects.get(id=blog_id)

   if request.method == "POST":

       blog.title = request.POST['title']
       blog.content = request.POST['content']

       if 'image' in request.FILES:
           blog.image = request.FILES['image']

       blog.save()

       return redirect('my_blogs')

   return render(request,'edit_blog.html',{'blog':blog})


def delete_blog(request, blog_id):

   blog = Blog.objects.get(id=blog_id)

   blog.delete()

   return redirect('my_blogs')

def view_blogs(request):

   blogs = Blog.objects.all()

   return render(request,'view_blogs_admin.html',{'blogs':blogs})

def my_profile(request):
    u=request.session.get('user_id')
    user = User.objects.get(id=u)
    user_profile = UserProfile.objects.get(USER=user)


    return render(request, 'my_profile.html',{'user':user, 'user_profile':user_profile})

def view_blogs_users(request):

   blogs = Blog.objects.all()

   return render(request,'view_blogs_users.html',{'blogs':blogs})

def delete_user(request, user_id):

   user = User.objects.get(id=user_id)

   user.delete()

   return redirect('view_users')

def edit_user(request, user_id):

   user = User.objects.get(id=user_id)
   user_profile = UserProfile.objects.get(USER=user)

   if request.method == "POST":

       user_profile.name = request.POST['name']
       user_profile.email = request.POST['email']
       user_profile.phone = request.POST['phone']
       user_profile.place = request.POST['place']
       user_profile.USER.username = request.POST['username']
       user_profile.USER.set_password(request.POST['password'])

       user_profile.save()
       user_profile.USER.save()

       return redirect('my_profile')

   return render(request,'edit_user.html',{'user':user, 'user_profile':user_profile})
