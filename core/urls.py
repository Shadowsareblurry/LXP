from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView  # Добавь этот импорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/auth/login/')), # Добавь эту строку
    path('students/', include('students.urls')),
    path('courses/', include('courses.urls')),
    path('auth/login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('auth/logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

]
from . import views

urlpatterns3 = [

    path('auth/register/', views.register, name='register'),
]