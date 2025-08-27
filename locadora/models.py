from django.db import models
from django.utils import timezone
from decimal import Decimal


class Emprestimo(models.Model):
    
    class Status(models.TextChoices):
        ATIVO = 'ATIVO', 'Ativo'
        FINALIZADO = 'FINALIZADO', 'Finalizado com Atraso'
        FINALIZADO_NO_PRAZO = 'FINALIZADO_NO_PRAZO', 'Finalizado no Prazo'

    nome_cliente = models.CharField(max_length=200, verbose_name="Nome do Cliente")
    item_locado = models.CharField(max_length=200, verbose_name="Automovel")
    valor = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor do Aluguel")
    data_inicio = models.DateField(default=timezone.now, verbose_name="Data de Início")
    data_final_prevista = models.DateField(verbose_name="Data Prevista de Devolução")
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Desconto")
    
    # Atributos controlados pelo sistema
    multa = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Multa Gerada")
    data_devolucao_efetiva = models.DateField(null=True, blank=True, verbose_name="Data Efetiva da Devolução")
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.ATIVO)

    # Métodos (Lógica de Negócio)
    def calcular_e_salvar_multa(self, taxa_percentual_por_dia: float = 2.0):
        """
        Calcula a multa, atualiza o status e salva o objeto no banco de dados.
        Esta é a principal regra de negócio do modelo.
        """
        if self.status != self.Status.ATIVO:
            return # Impede que um empréstimo já finalizado seja processado novamente.

        self.data_devolucao_efetiva = timezone.now().date() # Define a data de devolução como hoje
        
        if self.data_devolucao_efetiva > self.data_final_prevista:
            dias_de_atraso = (self.data_devolucao_efetiva - self.data_final_prevista).days
            valor_multa_diaria = self.valor * (Decimal(str(taxa_percentual_por_dia)) / Decimal('100.0'))
            self.multa = dias_de_atraso * valor_multa_diaria
            self.status = self.Status.FINALIZADO
        else:
            self.multa = Decimal('0.00')
            self.status = self.Status.FINALIZADO_NO_PRAZO
        
        self.save() # Salva as alterações no banco de dados

    @property
    def total_a_pagar(self):
        """
        Propriedade para calcular o valor final a ser pago. Usado na interface.
        """
        return (self.valor - self.desconto) + self.multa

    def __str__(self):
        return f"Empréstimo de '{self.item_locado}' para {self.nome_cliente}"