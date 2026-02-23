from django.contrib import admin
# Importando do projeto "biblio" a classe "Titles"
from biblio.models import Titles

# Decorator para inserção de nova area no admin do Django
@admin.register(Titles)
class BiblioAdmin (admin.ModelAdmin):
    list_display = ('id', 'name', 'author', 'genre', 'year')
