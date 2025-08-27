# locadora/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Emprestimo
from .forms import EmprestimoForm

def lista_emprestimos(request):

    emprestimos_ativos = Emprestimo.objects.filter(status=Emprestimo.Status.ATIVO).order_by('data_final_prevista')
    emprestimos_finalizados = Emprestimo.objects.exclude(status=Emprestimo.Status.ATIVO).order_by('-data_devolucao_efetiva')
    
    contexto = {
        'emprestimos_ativos': emprestimos_ativos,
        'emprestimos_finalizados': emprestimos_finalizados
    }
    return render(request, 'locadora/lista_emprestimos.html', contexto)

def detalhe_emprestimo(request, pk):
    
    emprestimo = get_object_or_404(Emprestimo, pk=pk)
    return render(request, 'locadora/detalhe_emprestimo.html', {'emprestimo': emprestimo})

def finalizar_emprestimo(request, pk):
 
    if request.method == 'POST':
        emprestimo = get_object_or_404(Emprestimo, pk=pk)
        emprestimo.calcular_e_salvar_multa()
        
        return redirect(reverse('detalhe_emprestimo', args=[pk]))
    
    return redirect(reverse('lista_emprestimos'))


def criar_emprestimo(request):
    if request.method == 'POST':
        form = EmprestimoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('lista_emprestimos'))
    else:
        form = EmprestimoForm()
    
    return render(request, 'locadora/form_emprestimo.html', {'form': form})