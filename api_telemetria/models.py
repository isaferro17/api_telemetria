from django.db import models

 
class Telemetria(models.Model):
    veiculo = models.ForeignKey('Veiculo', on_delete=models.CASCADE)
    data_hora = models.DateTimeField(auto_now_add=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    velocidade = models.IntegerField(default=0)
    ignicao = models.BooleanField(default=False)
 
    class Meta:
        verbose_name_plural = "Telemetrias"
class Marca(models.Model):
    nome = models.CharField(max_length=100)
 
class Modelo(models.Model):
    nome = models.CharField(max_length=100)
 
class Veiculo(models.Model):
    descricao = models.CharField(max_length=200)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE)
    modelo = models.ForeignKey(Modelo, on_delete=models.CASCADE)
    ano = models.IntegerField()
    horimetro = models.IntegerField()
 
class UnidadeMedida(models.Model):
    nome = models.CharField(max_length=50)
 
class Medicao(models.Model):
    tipo = models.CharField(max_length=100)
    unidade_medida = models.ForeignKey(UnidadeMedida, on_delete=models.CASCADE)
 
class MedicaoVeiculo(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    medicao = models.ForeignKey(Medicao, on_delete=models.CASCADE)
    data = models.DateTimeField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
