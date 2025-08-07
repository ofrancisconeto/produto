from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
import os 
from django.dispatch import receiver
from django.db.models.signals import pre_save, pre_delete

# Create your models here.

class Produto(models.Model):
    nome = models.CharField(max_length=150)
    quantidade = models.IntegerField(default=1)
    img = models.ImageField()

    @classmethod
    def novo(cls, nome, quantidade, imagem):
        return Produto.objects.create(nome=nome, quantidade=quantidade, img=imagem)
    

    @classmethod
    def vender(cls, id, quantidade, valor):
        quant = int(quantidade)
        val = int(valor)
        return Produto.objects.filter(id=id).update(quantidade = quant-val)
        
    @classmethod
    def listar(cls):
        return Produto.objects.all()
    
@receiver(pre_save, sender=Produto)
def ajustar_img_produto(sender, instance, **kwargs):
    if instance.img:
        instance.img.name = f"{os.path.basename(instance.img.name)}"
