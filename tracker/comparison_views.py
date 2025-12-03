from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Avg
from datetime import date
from .models import Transaction
from analytics.models import Persons, YearlyExpenses
from django.db.utils import DatabaseError, InterfaceError, OperationalError


@login_required
def compare_spending(request):
    """Compare user's spending against benchmarks from analytics data."""
    context = {'analytics_available': False, 'has_data': False}
    
    # Get user's current year spending
    current_year = date.today().year
    user_transactions = Transaction.objects.filter(
        user=request.user,
        date__year=current_year,
        transaction_type='expense'
    )
    
    user_total = user_transactions.aggregate(total=Sum('amount'))['total'] or 0
    
    # Category breakdown for user
    user_categories = {}
    for category in ['Food', 'Transport', 'Utilities', 'Entertainment', 'Healthcare', 'Shopping']:
        cat_total = user_transactions.filter(
            category__name=category
        ).aggregate(total=Sum('amount'))['total'] or 0
        user_categories[category.lower()] = float(cat_total)
    
    context.update({
        'has_data': user_total > 0,
        'user_total': user_total,
        'user_categories': user_categories,
    })
    
    # Try to get benchmark data from analytics DB
    try:
        # Check if data exists first
        data_count = YearlyExpenses.objects.count()
        if data_count == 0:
            # No data loaded yet
            return render(request, 'tracker/compare.html', context)
        
        # Get average spending from analytics data
        avg_spending = YearlyExpenses.objects.filter(
            year=current_year
        ).aggregate(avg=Avg('total_year'))['avg'] or 0
        
        # Category averages
        benchmark_categories = {
            'food': YearlyExpenses.objects.filter(year=current_year).aggregate(avg=Avg('food_total'))['avg'] or 0,
            'fuel': YearlyExpenses.objects.filter(year=current_year).aggregate(avg=Avg('fuel_total'))['avg'] or 0,
            'entertainment': YearlyExpenses.objects.filter(year=current_year).aggregate(avg=Avg('entertainment_total'))['avg'] or 0,
            'healthcare': YearlyExpenses.objects.filter(year=current_year).aggregate(avg=Avg('health_total'))['avg'] or 0,
        }
        
        # Calculate comparison percentages
        comparison = {}
        if user_total > 0:
            comparison['vs_average'] = ((user_total - float(avg_spending)) / float(avg_spending) * 100) if avg_spending else 0
            comparison['status'] = 'below' if user_total < avg_spending else 'above'
        
        context.update({
            'analytics_available': True,
            'avg_spending': avg_spending,
            'benchmark_categories': benchmark_categories,
            'comparison': comparison,
        })
        
    except (InterfaceError, OperationalError, DatabaseError, Exception):
        # Analytics DB not available - that's okay, show user data only
        pass
    
    return render(request, 'tracker/compare.html', context)
