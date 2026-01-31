from django.db import models


# Guarda fatos aleatórios sobre gatos vindos de uma API
class CatFact(models.Model):
    fact = models.TextField()  # texto do fato
    length = models.IntegerField()  # tamanho do texto
    source = models.CharField(max_length=100)  # de onde veio o dado
    created_at = models.DateTimeField(auto_now_add=True)  # quando salvou

    def __str__(self):
        return self.fact[:50]

