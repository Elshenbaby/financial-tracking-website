from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.db.models import Sum, Q
from datetime import datetime, date, timedelta
from calendar import monthrange
from .models import Transaction, Category, Budget, UserProfile


def home(request):
    """Home page view"""
    return render(request, 'tracker/home.html')


def signup(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create user profile
            UserProfile.objects.create(user=user)
            # Create default categories
            default_categories = [
                ('Salary', 'income'),
                ('Freelance', 'income'),
                ('Food', 'expense'),
                ('Transport', 'expense'),
                ('Utilities', 'expense'),
                ('Entertainment', 'expense'),
                ('Healthcare', 'expense'),
                ('Shopping', 'expense'),
            ]
            for name, cat_type in default_categories:
                Category.objects.create(name=name, category_type=cat_type, user=user)
            
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'tracker/signup.html', {'form': form})


@login_required
def dashboard(request):
    """Main dashboard view with financial overview"""
    user = request.user
    current_month = date.today().replace(day=1)
    last_month = (current_month - monthrange(current_month.year, current_month.month)[1] * timedelta(days=1)).replace(day=1)
    
    # Get current month's transactions
    month_transactions = Transaction.objects.filter(
        user=user,
        date__year=current_month.year,
        date__month=current_month.month
    )
    
    # Get last month's transactions
    last_month_transactions = Transaction.objects.filter(
        user=user,
        date__year=last_month.year,
        date__month=last_month.month
    )
    
    # Calculate current month totals
    total_income = month_transactions.filter(transaction_type='income').aggregate(
        total=Sum('amount'))['total'] or 0
    total_expenses = month_transactions.filter(transaction_type='expense').aggregate(
        total=Sum('amount'))['total'] or 0
    balance = total_income - total_expenses
    
    # Calculate last month totals for comparison
    last_month_income = last_month_transactions.filter(transaction_type='income').aggregate(
        total=Sum('amount'))['total'] or 0
    last_month_expenses = last_month_transactions.filter(transaction_type='expense').aggregate(
        total=Sum('amount'))['total'] or 0
    
    # Calculate percentage changes
    income_change = ((total_income - last_month_income) / last_month_income * 100) if last_month_income > 0 else 0
    expense_change = ((total_expenses - last_month_expenses) / last_month_expenses * 100) if last_month_expenses > 0 else 0
    
    # Get transaction counts
    total_transactions = month_transactions.count()
    income_count = month_transactions.filter(transaction_type='income').count()
    expense_count = month_transactions.filter(transaction_type='expense').count()
    
    # Get recent transactions
    recent_transactions = Transaction.objects.filter(user=user).order_by('-date')[:10]
    
    # Category-wise spending (top 10)
    category_expenses = Transaction.objects.filter(
        user=user,
        transaction_type='expense',
        date__year=current_month.year,
        date__month=current_month.month
    ).values('category__name').annotate(total=Sum('amount')).order_by('-total')[:10]
    
    # Calculate category percentages and rename field
    category_expenses_list = []
    for category in category_expenses:
        category_expenses_list.append({
            'name': category['category__name'],
            'total': category['total'],
            'percentage': (category['total'] / total_expenses * 100) if total_expenses > 0 else 0
        })
    
    # Income sources breakdown
    income_sources = Transaction.objects.filter(
        user=user,
        transaction_type='income',
        date__year=current_month.year,
        date__month=current_month.month
    ).values('category__name').annotate(total=Sum('amount')).order_by('-total')
    
    # Calculate income percentages and rename field
    income_sources_list = []
    for source in income_sources:
        income_sources_list.append({
            'name': source['category__name'],
            'total': source['total'],
            'percentage': (source['total'] / total_income * 100) if total_income > 0 else 0
        })
    
    # Daily spending trend (last 7 days)
    today = date.today()
    daily_spending = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        day_expense = Transaction.objects.filter(
            user=user,
            transaction_type='expense',
            date=day
        ).aggregate(total=Sum('amount'))['total'] or 0
        daily_spending.append({
            'date': day,
            'amount': day_expense
        })
    
    # Average daily spending this month
    days_passed = (date.today() - current_month).days + 1
    avg_daily_expense = total_expenses / days_passed if days_passed > 0 else 0
    
    # Projected monthly spending
    days_in_month = monthrange(current_month.year, current_month.month)[1]
    projected_expenses = avg_daily_expense * days_in_month
    
    # Savings rate
    savings_rate = ((total_income - total_expenses) / total_income * 100) if total_income > 0 else 0
    
    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'balance': balance,
        'income_change': income_change,
        'expense_change': expense_change,
        'total_transactions': total_transactions,
        'income_count': income_count,
        'expense_count': expense_count,
        'recent_transactions': recent_transactions,
        'category_expenses': category_expenses_list,
        'income_sources': income_sources_list,
        'daily_spending': daily_spending,
        'avg_daily_expense': avg_daily_expense,
        'projected_expenses': projected_expenses,
        'savings_rate': savings_rate,
        'current_month': current_month,
        'last_month': last_month,
        'last_month_income': last_month_income,
        'last_month_expenses': last_month_expenses,
    }
    return render(request, 'tracker/dashboard.html', context)


@login_required
def add_transaction(request):
    """Add a new transaction"""
    if request.method == 'POST':
        transaction_type = request.POST.get('transaction_type')
        category_id = request.POST.get('category')
        amount = request.POST.get('amount')
        description = request.POST.get('description', '')
        date_str = request.POST.get('date')
        
        category = get_object_or_404(Category, id=category_id, user=request.user)
        
        Transaction.objects.create(
            user=request.user,
            transaction_type=transaction_type,
            category=category,
            amount=amount,
            description=description,
            date=date_str
        )
        messages.success(request, 'Transaction added successfully!')
        return redirect('dashboard')
    
    income_categories = Category.objects.filter(user=request.user, category_type='income')
    expense_categories = Category.objects.filter(user=request.user, category_type='expense')
    
    context = {
        'income_categories': income_categories,
        'expense_categories': expense_categories,
        'today': date.today(),
    }
    return render(request, 'tracker/add_transaction.html', context)


@login_required
def transactions_list(request):
    """List all transactions with filtering"""
    transactions = Transaction.objects.filter(user=request.user)
    
    # Apply filters
    transaction_type = request.GET.get('type')
    category_id = request.GET.get('category')
    month = request.GET.get('month')
    
    if transaction_type:
        transactions = transactions.filter(transaction_type=transaction_type)
    if category_id:
        transactions = transactions.filter(category_id=category_id)
    if month:
        month_date = datetime.strptime(month, '%Y-%m')
        transactions = transactions.filter(
            date__year=month_date.year,
            date__month=month_date.month
        )
    
    categories = Category.objects.filter(user=request.user)
    
    context = {
        'transactions': transactions,
        'categories': categories,
    }
    return render(request, 'tracker/transactions.html', context)


@login_required
def delete_transaction(request, transaction_id):
    """Delete a transaction"""
    transaction = get_object_or_404(Transaction, id=transaction_id, user=request.user)
    transaction.delete()
    messages.success(request, 'Transaction deleted successfully!')
    return redirect('transactions')


@login_required
def powerbi_dashboard(request):
    """Power BI dashboard view"""
    context = {
        'powerbi_report_url': 'https://app.powerbi.com/groups/me/reports/867ab125-fe6e-4746-8aa3-b1fea10564ae/81efa08f12d7b89b1780?experience=power-bi'
    }
    return render(request, 'tracker/powerbi.html', context)
