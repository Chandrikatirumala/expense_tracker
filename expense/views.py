from django.shortcuts import render,redirect
from .forms import ExpenseForm
from .models import Expense
from django.db.models import Sum,Max
from django.contrib.auth.decorators import login_required
@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)
    total=expenses.aggregate(Sum('amount'))
    count=expenses.count()
    highest=expenses.aggregate(Max('amount'))

    return render(
        request,
        'expense/expense_list.html',
        {
            'expenses': expenses,
            'total':total,
            'count':count,
            'highest':highest
        }
    )

@login_required
def add_expense(request):
    if request.method == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense=form.save(commit=False)
            expense.user=request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()

    return render(request, 'expense/add_expense.html',
                  {'form': form})

def update_expense(request, id):
    expense = Expense.objects.get(id=id)

    if request.method == "POST":
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            return redirect('expense_list')

    else:
        form = ExpenseForm(instance=expense)

    return render(
        request,
        'expense/update_expense.html',
        {'form': form}
    )

def delete_expense(request, id):
    expense = Expense.objects.get(id=id)

    expense.delete()

    return redirect('expense_list')