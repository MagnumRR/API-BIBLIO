# Importando o módulo JSON
import json
# Importando o módulo "http"
from django.http import JsonResponse
# importando a classe "Titles" do arquivo models.py
from biblio.models import Titles
from django.urls import path
# Importando do decorator o módulo de segurança "csrf"
from django.views.decorators.csrf import csrf_exempt
# Importando dos atalhos do Django a função de objeto não encontrado
from django.shortcuts import get_object_or_404

# Funcionalidade para listar e adicionar novo livro
@csrf_exempt
def book_list_create_view (request):
    # Aqui realiza-se a consulta de todo o acervo de livros
    if request.method == 'GET':
        book = Titles.objects.all()
        books = [
            {
                'id':lbook.id, 'name':lbook.name, 'author':lbook.author, 'genre': lbook.genre, 'year':lbook.year    
            } for lbook in book
            ]
        return JsonResponse(books, safe=False)
    # Aqui adiciona-se um novo registro de livro
    elif request.method == 'POST':
        dados = json.loads(request.body.decode('utf-8'))
        new_book = Titles(name=dados['name'] ,author=dados['author'], genre=dados['genre'], year=dados['year'])
        new_book.save()
        return JsonResponse ({'message':f"O Livro: '{new_book.name}' foi adicionado com sucesso!"},status=201)

# Funcionalidade para detalhar um determinado livro e excluir livro    
@csrf_exempt    
def book_detail_view(request, pk):
    book = get_object_or_404(Titles, pk=pk)
    
    # Aqui realiza-se a consulta ao livro, com base no "id"
    if request.method == 'GET':
        dados = [{'id':book.id, 'name': book.name,'author':book.author, 'genre':book.genre, 'year':book.year}]
        return JsonResponse(dados, safe=False)
    # Aqui realiza-se atulização do livro específico
    elif request.method == 'PUT':
        dados = json.loads(request.body.decode('utf-8'))
        book.name = dados['name']
        book.author = dados['author']
        book.genre = dados['genre']
        book.year = dados['year']
        book.save()
        return JsonResponse({'message':f"O livro: '{book.name}' foi atualizado com sucesso"},status=200)
    # Aqui realiza-se a exclusão do livro específico
    elif request.method == 'DELETE':
        book.delete()
        return JsonResponse({'message':f"O livro: '{book.name}' foi deletado com sucesso"},status=204)
            
# Arquivo "models.py":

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