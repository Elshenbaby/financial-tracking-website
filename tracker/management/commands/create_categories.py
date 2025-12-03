from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tracker.models import Category


class Command(BaseCommand):
    help = 'Creates default categories for a user'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username to add categories for')

    def handle(self, *args, **options):
        username = options['username']
        
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'User "{username}" does not exist'))
            return
        
        # Default expense categories
        expense_categories = [
            'Food & Dining',
            'Transportation',
            'Shopping',
            'Entertainment',
            'Bills & Utilities',
            'Healthcare',
            'Education',
            'Other Expenses'
        ]
        
        # Default income categories
        income_categories = [
            'Salary',
            'Freelance',
            'Business',
            'Investment',
            'Gift',
            'Other Income'
        ]
        
        created_count = 0
        
        # Create expense categories
        for cat_name in expense_categories:
            category, created = Category.objects.get_or_create(
                user=user,
                name=cat_name,
                defaults={'category_type': 'expense'}
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created expense category: {cat_name}'))
        
        # Create income categories
        for cat_name in income_categories:
            category, created = Category.objects.get_or_create(
                user=user,
                name=cat_name,
                defaults={'category_type': 'income'}
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created income category: {cat_name}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nTotal categories created: {created_count}'))
        self.stdout.write(self.style.SUCCESS(f'User "{username}" now has {Category.objects.filter(user=user).count()} categories'))
