import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_tracker.settings')
django.setup()

from django.contrib.auth.models import User
from tracker.models import Category

# Get the user
user = User.objects.get(username='msi')

# Expense categories
expense_categories = [
    'Food & Dining',
    'Groceries',
    'Transportation',
    'Shopping',
    'Entertainment',
    'Bills & Utilities',
    'Healthcare',
    'Education',
    'Housing/Rent',
    'Personal Care',
    'Subscriptions',
    'Gifts & Donations',
    'Travel',
    'Insurance',
    'Car Maintenance',
    'Pet Care',
    'Home Improvement',
    'Clothing',
    'Sports & Fitness',
    'Other Expenses'
]

# Income categories
income_categories = [
    'Salary',
    'Freelance',
    'Business Income',
    'Investment Returns',
    'Bonus',
    'Gift Received',
    'Refund',
    'Rental Income',
    'Side Hustle',
    'Other Income'
]

created_expense = 0
created_income = 0

# Create expense categories
for cat_name in expense_categories:
    category, created = Category.objects.get_or_create(
        user=user,
        name=cat_name,
        defaults={'category_type': 'expense'}
    )
    if created:
        created_expense += 1
        print(f'✓ Created expense category: {cat_name}')

# Create income categories
for cat_name in income_categories:
    category, created = Category.objects.get_or_create(
        user=user,
        name=cat_name,
        defaults={'category_type': 'income'}
    )
    if created:
        created_income += 1
        print(f'✓ Created income category: {cat_name}')

print(f'\n🎉 Done!')
print(f'   Expense categories created: {created_expense}')
print(f'   Income categories created: {created_income}')
print(f'   Total categories: {Category.objects.filter(user=user).count()}')
