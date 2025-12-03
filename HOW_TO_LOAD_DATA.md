# How to Load Your Analytics Data

You moved `Data_wallet(SQL).sql` into the project folder—that's great! But we need the **original data** to import it.

## The Problem
Your SQL file is written for SQL Server and references a table called `Data_wallet` that doesn't exist yet.

## The Solution - Choose One:

### Option 1: Do you have the original Excel/CSV file?
If you have the cleaned data in Excel or CSV format (the file that was used to create that SQL):

1. **Export it to CSV files**:
   - Save 3 separate CSV files with these exact names:
     - `persons.csv` - one row per person
     - `yearly_expenses.csv` - expense data by year
     - `yearly_growth.csv` - growth calculations

2. **Create a `data` folder** in your project:
   ```
   c:\Users\Msi\Desktop\fin tracking web\data\
   ```

3. **Put the CSV files in the data folder**

4. **Run the import command**:
   ```powershell
   python manage.py import_analytics
   ```

5. **Refresh the Insights and Compare pages** - they'll now show your data!

### Option 2: Use sample/dummy data
If you don't have the original file, I can:
- Create a small sample dataset for testing
- Or skip the analytics entirely (the website works fine without it)

### Option 3: Skip analytics for now
The website is **100% functional** without the analytics data:
- Users can track their own spending
- Dashboard shows personal data
- The Compare/Insights pages just won't show benchmarks yet

---

## Current Status

✅ Analytics tables created in SQLite
✅ Import command ready (`python manage.py import_analytics`)
⏳ Waiting for CSV data files

**What do you have?**
- The original Excel/CSV file? → Use Option 1
- Just the SQL file? → Tell me and I'll help convert it
- Neither? → Option 2 or 3
