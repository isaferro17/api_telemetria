from django.db import models

class Marca(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Modelo(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class UnidadeMedida(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return self.nome

class Medicao(models.Model):
    tipo = models.CharField(max_length=100)
    unidade_medida = models.ForeignKey(UnidadeMedida, on_delete=models.DO_NOTHING)

    def __str__(self):
        return self.tipo

class Veiculo(models.Model):
    descricao = models.CharField(max_length=255)
    marca = models.ForeignKey(Marca, on_delete=models.DO_NOTHING)
    modelo = models.ForeignKey(Modelo, on_delete=models.DO_NOTHING)
    ano = models.IntegerField()
    horimetro = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.descricao} ({self.ano})"

class MedicaoVeiculo(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    medicao = models.ForeignKey(Medicao, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    