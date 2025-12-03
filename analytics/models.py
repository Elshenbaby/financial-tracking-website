from django.db import models


class Persons(models.Model):
    person_id = models.IntegerField(primary_key=True)
    full_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=1, null=True, blank=True)
    household_size = models.IntegerField(null=True, blank=True)
    num_children = models.IntegerField(null=True, blank=True)
    income_group = models.CharField(max_length=50, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        app_label = 'analytics'
        managed = True  # Allow Django to create tables in SQLite
        db_table = 'analytics_persons'

    def __str__(self):
        return f"{self.full_name or self.person_id}"


class YearlyExpenses(models.Model):
    expense_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Persons, on_delete=models.CASCADE, db_column='person_id')
    year = models.IntegerField()

    food_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    fuel_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    education_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    health_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    rent_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    entertainment_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    vacation_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    groceries_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    outings_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    clothing_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    other_total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total_year = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    class Meta:
        app_label = 'analytics'
        managed = True  # Allow Django to create tables in SQLite
        db_table = 'analytics_yearly_expenses'


class YearlyGrowth(models.Model):
    growth_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Persons, on_delete=models.CASCADE, db_column='person_id')
    year_from = models.IntegerField()
    year_to = models.IntegerField()
    total_yoy = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    pct_change = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)

    class Meta:
        app_label = 'analytics'
        managed = True  # Allow Django to create tables in SQLite
        db_table = 'analytics_yearly_growth'