from django.db import models

class Jogo(models.Model):
    titulo = models.CharField(max_length=255)
    desenvolvedora = models.CharField(max_length=20, blank=True, null=True)
    ano_lancamento = models.IntegerField()
    plataforma = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.titulo}'