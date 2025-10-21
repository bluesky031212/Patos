from django.urls import path

from . import views

app_name = 'app1'

urlpatterns = [
    path('', views.home, name='home'),
    path('see-the-duck/', views.seeduck, name='see-the-duck')
]