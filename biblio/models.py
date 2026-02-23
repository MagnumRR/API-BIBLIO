from django.db import models
# Importando o módulo "http" do Django
from django.http import JsonResponse

# Foi criada a classe Titles com seus campos para persistência no banco de dados.
class Titles (models.Model):
    name = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    year = models.IntegerField(default=0)
    
    # Aqui cria-se um ajuste para exibição dos nomes em vez de objetos da classe
    def __str__(self):
        return f"{self.name} - {self.author} - {self.genre} - {self.year}"


