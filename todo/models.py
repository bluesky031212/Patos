from django.db import models

# Create your models here.
class tarefa(models.Model):
    nome = models.CharField(max_length=100)
    realizado = models.BooleanField(default=False)
    data = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome.capitalize()