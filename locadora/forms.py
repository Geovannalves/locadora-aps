from django import forms
from .models import Emprestimo

class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = [
            'nome_cliente', 
            'item_locado', 
            'valor', 
            'data_final_prevista', 
            'desconto'
        ]
        
        widgets = {
            'data_final_prevista': forms.DateInput(attrs={'type': 'date'}),
            'nome_cliente': forms.TextInput(attrs={'placeholder': 'Nome completo do cliente'}),
            'item_locado': forms.TextInput(attrs={'placeholder': 'Automovel'}),
            'valor': forms.NumberInput(attrs={'placeholder': 'Ex: 50.00'}),
            'desconto': forms.NumberInput(attrs={'placeholder': 'Ex: 5.00'}),
        }