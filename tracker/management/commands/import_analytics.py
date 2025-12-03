from django.core.management.base import BaseCommand
from analytics.models import Persons, YearlyExpenses, YearlyGrowth
import csv
import os


class Command(BaseCommand):
    help = 'Import analytics data from CSV files into SQLite database'

    def handle(self, *args, **options):
        base_dir = os.path.join(os.getcwd(), 'data')
        
        # Check if data directory exists
        if not os.path.exists(base_dir):
            self.stdout.write(self.style.ERROR(f'Data directory not found: {base_dir}'))
            self.stdout.write('Please create a "data" folder and add your CSV files:')
            self.stdout.write('  - persons.csv')
            self.stdout.write('  - yearly_expenses.csv')
            self.stdout.write('  - yearly_growth.csv')
            return
        
        # Import Persons
        persons_file = os.path.join(base_dir, 'persons.csv')
        if os.path.exists(persons_file):
            self.stdout.write('Importing persons...')
            with open(persons_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    Persons.objects.using('default').update_or_create(
                        person_id=int(row['person_id']),
                        defaults={
                            'full_name': row.get('full_name', ''),
                            'email': row.get('email', ''),
                            'age': int(row['age']) if row.get('age') else None,
                            'gender': row.get('gender', ''),
                            'household_size': int(row['household_size']) if row.get('household_size') else None,
                            'num_children': int(row['num_children']) if row.get('num_children') else None,
                            'income_group': row.get('income_group', ''),
                            'city': row.get('city', ''),
                        }
                    )
                    count += 1
            self.stdout.write(self.style.SUCCESS(f'✓ Imported {count} persons'))
        else:
            self.stdout.write(self.style.WARNING(f'File not found: {persons_file}'))
        
        # Import Yearly Expenses
        expenses_file = os.path.join(base_dir, 'yearly_expenses.csv')
        if os.path.exists(expenses_file):
            self.stdout.write('Importing yearly expenses...')
            with open(expenses_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    person = Persons.objects.using('default').get(person_id=int(row['person_id']))
                    YearlyExpenses.objects.using('default').create(
                        person=person,
                        year=int(row['year']),
                        food_total=float(row.get('food_total', 0) or 0),
                        fuel_total=float(row.get('fuel_total', 0) or 0),
                        education_total=float(row.get('education_total', 0) or 0),
                        health_total=float(row.get('health_total', 0) or 0),
                        rent_total=float(row.get('rent_total', 0) or 0),
                        entertainment_total=float(row.get('entertainment_total', 0) or 0),
                        vacation_total=float(row.get('vacation_total', 0) or 0),
                        groceries_total=float(row.get('groceries_total', 0) or 0),
                        outings_total=float(row.get('outings_total', 0) or 0),
                        clothing_total=float(row.get('clothing_total', 0) or 0),
                        other_total=float(row.get('other_total', 0) or 0),
                        total_year=float(row.get('total_year', 0) or 0),
                    )
                    count += 1
            self.stdout.write(self.style.SUCCESS(f'✓ Imported {count} expense records'))
        else:
            self.stdout.write(self.style.WARNING(f'File not found: {expenses_file}'))
        
        # Import Yearly Growth
        growth_file = os.path.join(base_dir, 'yearly_growth.csv')
        if os.path.exists(growth_file):
            self.stdout.write('Importing yearly growth...')
            with open(growth_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    person = Persons.objects.using('default').get(person_id=int(row['person_id']))
                    YearlyGrowth.objects.using('default').create(
                        person=person,
                        year_from=int(row['year_from']),
                        year_to=int(row['year_to']),
                        total_yoy=float(row.get('total_yoy', 0) or 0),
                        pct_change=float(row.get('pct_change', 0) or 0),
                    )
                    count += 1
            self.stdout.write(self.style.SUCCESS(f'✓ Imported {count} growth records'))
        else:
            self.stdout.write(self.style.WARNING(f'File not found: {growth_file}'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Import complete!'))
        self.stdout.write('Run the server and visit /insights/ or /compare/ to see your data.')
