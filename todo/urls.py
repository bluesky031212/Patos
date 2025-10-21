from django.urls import path

from . import views

app_name = 'todo'

urlpatterns = [
    path('', views.home, name='home'),
    path('del/<int:id>', views.eliminar, name="eliminar")
]