from django.db import models
from django.contrib.auth.models import User



class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15)
    endereco = models.CharField(max_length=255)

    def __str__(self):
        return self.nome

class Quarto(models.Model):
    numero = models.IntegerField(unique=True)
    tipo = models.CharField(max_length=100)  # Ex: "Simples", "Luxo", "Suite"
    descricao = models.TextField()
    preco_diaria = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Quarto {self.numero} - {self.tipo}"

class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    quarto = models.ForeignKey(Quarto, on_delete=models.CASCADE)
    data_checkin = models.DateField()
    data_checkout = models.DateField()
    data_reserva = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reserva {self.id} para {self.cliente.nome}"

class Pagamento(models.Model):
    reserva = models.OneToOneField(Reserva, on_delete=models.CASCADE)
    valor_pago = models.DecimalField(max_digits=10, decimal_places=2)
    data_pagamento = models.DateTimeField(auto_now_add=True)
    metodo_pagamento = models.CharField(max_length=50)  # Ex: "Cartão", "Dinheiro"

    def __str__(self):
        return f"Pagamento da reserva {self.reserva.id}"

class Funcionario(models.Model):
    nome = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100)
    salario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome

class Servico(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome

class PedidoServico(models.Model):
    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE)
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido de {self.servico.nome} para reserva {self.reserva.id}"

class Avaliacao(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nota = models.IntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])
    comentario = models.TextField()
    data_avaliacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Avaliação de {self.cliente.nome}"

class CategoriaQuarto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class FuncionarioReserva(models.Model):
    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE)
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    data_atendimento = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Atendimento da reserva {self.reserva.id} por {self.funcionario.nome}"

class Estoque(models.Model):
    nome_produto = models.CharField(max_length=100)
    quantidade = models.IntegerField()
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome_produto


class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    foto = models.ImageField(upload_to='fotos_perfil/', blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    # Pode adicionar outros campos

    def __str__(self):
        return self.user.username