## Analytics Data Integration - Setup Guide

Your finance tracker now supports external analytics data from your `Data_wallet` dataset. You have **two options**:

### Option 1: SQL Server Connection (Advanced)

If you have SQL Server installed and want live connectivity:

1. **Install SQL Server** (if not already installed):
   - Download SQL Server Express (free): https://www.microsoft.com/en-us/sql-server/sql-server-downloads
   - Or use an existing instance

2. **Create the database and tables**:
   - Open SQL Server Management Studio (SSMS)
   - Run the SQL script at `c:\Users\Msi\Desktop\Data_wallet(SQL).sql`
   - This creates `DataWalletDB` with tables: `Persons`, `Yearly__Expenses`, `Yearly_Growth`

3. **Install Microsoft ODBC Driver 17 or 18** (recommended):
   - Download from: https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
   - Or use the legacy "SQL Server" driver (already on your PC)

4. **Configure `.env`** in your project root:
   ```
   ANALYTICS_DB_NAME=DataWalletDB
   ANALYTICS_DB_HOST=localhost
   ANALYTICS_DB_PORT=1433
   ANALYTICS_DB_USER=
   ANALYTICS_DB_PASSWORD=
   ANALYTICS_ODBC_DRIVER=
   ```
   Leave USER/PASSWORD empty for Windows Authentication

5. **Restart the server** and visit http://127.0.0.1:8000/insights/

### Option 2: Import from CSV (Simpler)

If you don't have SQL Server or prefer to keep everything in SQLite:

1. **Export your data** to CSV files:
   - `persons.csv` - with columns: person_id, full_name, email, age, gender, household_size, num_children, income_group, city
   - `yearly_expenses.csv` - with columns: person_id, year, food_total, fuel_total, education_total, health_total, rent_total, entertainment_total, vacation_total, groceries_total, outings_total, clothing_total, other_total, total_year
   - `yearly_growth.csv` - with columns: person_id, year_from, year_to, total_yoy, pct_change

2. **Place CSV files** in: `c:\Users\Msi\Desktop\fin tracking web\data\`

3. **Run import command**:
   ```powershell
   python manage.py import_analytics_csv
   ```

4. **View insights** at http://127.0.0.1:8000/insights/

---

## Current Status

- ✅ Finance tracker fully working (SQLite database)
- ✅ User authentication, transactions, categories, budgets
- ✅ Dashboard with personal finance overview
- ⏳ Analytics integration ready (choose Option 1 or 2 above)

The Insights page will show a friendly warning until you complete one of the setup options above. The rest of the site works perfectly without it!
