from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login_view', views.login_view, name='login_view'),
    path('register_view', views.register_view, name='register_view'),
    path('userhome', views.userhome, name='userhome'),
    path('adminhome', views.adminhome, name='adminhome'),
    path('view_users', views.view_users, name='view_users'),
    path('add_blog', views.add_blog, name='add_blog'),
    path('my_blogs', views.my_blogs, name='my_blogs'),
    path('edit_blog/<int:blog_id>/', views.edit_blog, name='edit_blog'),
    path('delete_blog/<int:blog_id>/', views.delete_blog, name='delete_blog'),
    path('view_blogs', views.view_blogs, name='view_blogs'),
    path('my_profile', views.my_profile, name='my_profile'),
    path('view_blogs_users', views.view_blogs_users, name='view_blogs_users'),
    path('delete_user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('edit_user/<int:user_id>/', views.edit_user, name='edit_user'),
    ]
