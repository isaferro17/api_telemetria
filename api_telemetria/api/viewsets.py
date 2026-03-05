from rest_framework import viewsets
from api_telemetria import models
from api_telemetria.api import serializers
from drf_yasg.utils import swagger_auto_schema

class TelemetriaViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.MedicaoVeiculoSerializer
    queryset = models.MedicaoVeiculo.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de telemetria",
        responses={200: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de telemetria",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro da telemetria conforme o ID informado",
        responses={200: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera os dados de telemetria conforme os dados passados, para o Id informado",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de telemetria",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class MarcaViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.MarcaSerializer
    queryset = models.Marca.objects.all()
    @swagger_auto_schema(
        operation_description="Informações sobre a marca do equipamento",
        responses={200: serializers.MarcaSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de uma marca no sistema",
        responses={201: serializers.MarcaSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro de uma marca conforme o ID informado",
        responses={200: serializers.MarcaSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera a marca conforme os dados passados, para o Id informado",
        responses={201: serializers.MarcaSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações sobre as marcas já registradas",
        responses={201: serializers.MedicaoSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    

class ModeloViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.ModeloSerializer
    queryset = models.Modelo.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações os modelos já registrados ",
        responses={200: serializers.ModeloSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de tipo de modelo",
        responses={201: serializers.ModeloSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro dos modelos das máquinas conforme o ID informado",
        responses={200: serializers.ModeloSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera o modelo conforme os dados passados, para o Id informado",
        responses={201: serializers.ModeloSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações dos modelos de máquinas",
        responses={201: serializers.ModeloSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class UnidadeMedidaViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.UnidadeMedidaSerializer
    queryset = models.UnidadeMedida.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações sobre as unidades de medida",
        responses={200: serializers.UnidadeMedidaSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de tipo de medição",
        responses={201: serializers.UnidadeMedidaSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro de tipo de unidade de medida conforme o ID informado",
        responses={200: serializers.UnidadeMedidaSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera o tipo de unidade de media conforme os dados passados, para o Id informado",
        responses={201: serializers.UnidadeMedidaSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de tipos de unidade de medida",
        responses={201: serializers.UnidadeMedidaSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class MedicaoViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.MedicaoSerializer
    queryset = models.Medicao.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de tipos de medição ",
        responses={200: serializers.MedicaoSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de tipo de medição",
        responses={201: serializers.MedicaoSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro de tipo de medição conforme o ID informado",
        responses={200: serializers.MedicaoSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera o tipo de medição conforme os dados passados, para o Id informado",
        responses={201: serializers.MedicaoSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de tipos de medição ",
        responses={201: serializers.MedicaoSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


class VeiculoViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.VeiculoSerializer
    queryset = models.Veiculo.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de tipos de veículos",
        responses={200: serializers.VeiculoSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro dos tipos de veículos",
        responses={201: serializers.VeiculoSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro dos tipos de veículos conforme o ID informado",
        responses={200: serializers.VeiculoSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera os tipos de veículos conforme os dados passados, para o Id informado",
        responses={201: serializers.VeiculoSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações dos tipos de veículos ",
        responses={201: serializers.VeiculoSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class MedicaoVeiculoViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.MedicaoVeiculoSerializer
    queryset = models.MedicaoVeiculo.objects.all()
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações de tipos de medição de veículos",
        responses={200: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Cria um novo registro de tipo de medição de veículos",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna o registro das medições de veículos conforme o ID informado",
        responses={200: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera as medições dos veículos conforme os dados passados, para o Id informado",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Retorna todas as  informações das medições de veículos",
        responses={201: serializers.MedicaoVeiculoSerializer(many= True)}
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)