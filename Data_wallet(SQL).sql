CREATE DATABASE DataWalletDB
	use DataWalletDB


CREATE TABLE Persons (
    person_id INT PRIMARY KEY,
    full_name NVARCHAR(100),
    email NVARCHAR(150),
    age INT,
    gender CHAR(1),
    household_size INT,
    num_children INT,
    income_group NVARCHAR(50),
    city NVARCHAR(100)
);

CREATE TABLE Yearly__Expenses (
    expense_id INT IDENTITY(1,1) PRIMARY KEY,
    person_id INT,
    year INT,
    food_total DECIMAL(12,2),
    fuel_total DECIMAL(12,2),
    education_total DECIMAL(12,2),
    health_total DECIMAL(12,2),
    rent_total DECIMAL(12,2),
	entertainment_total DECIMAL (12,2),
	vacation_total DECIMAL (12,2),
	groceries_total DECIMAL (12,2),
	outings_total  DECIMAL (12,2),
	clothing_total DECIMAL (12,2),
    other_total DECIMAL(12,2),
    total_year DECIMAL(12,2),
    FOREIGN KEY (person_id) REFERENCES Persons(person_id)
);

CREATE TABLE Yearly_Growth (
    growth_id INT IDENTITY(1,1) PRIMARY KEY,
    person_id INT,
    year_from INT,
    year_to INT,
    total_yoy DECIMAL(12,2),
    pct_change DECIMAL(6,2),
    FOREIGN KEY (person_id) REFERENCES Persons(person_id)
);	


INSERT INTO Persons (person_id, full_name, email, age, gender, household_size, num_children, income_group, city)
SELECT
    person_id, full_name, email, age, gender, household_size, num_children, income_group, city
FROM Data_wallet;

select * from Persons 

INSERT INTO Yearly__Expenses (person_id, year, food_total, fuel_total, education_total, health_total, rent_total, entertainment_total, vacation_total, groceries_total, outings_total, clothing_total, other_total, total_year)
SELECT person_id, 2022, food_total_2022, fuel_total_2022, education_total_2022, health_total_2022, rent_total_2022, entertainment_total_2022, vacation_total_2022, groceries_total_2022, outings_total_2022, clothing_total_2022, other_total_2022, total_year_2022
FROM Data_wallet
UNION ALL
SELECT person_id, 2023, food_total_2023, fuel_total_2023, education_total_2023, health_total_2023, rent_total_2023, entertainment_total_2023, vacation_total_2023, groceries_total_2023, outings_total_2023, clothing_total_2023, other_total_2023, total_year_2023
FROM Data_wallet
UNION ALL
SELECT person_id, 2024, food_total_2024, fuel_total_2024, education_total_2024, health_total_2024, rent_total_2024, entertainment_total_2024, vacation_total_2024, groceries_total_2024, outings_total_2024, clothing_total_2024, other_total_2024, total_year_2024
FROM Data_wallet
UNION ALL
SELECT person_id, 2025, food_total_2025, fuel_total_2025,  education_total_2025, health_total_2025, rent_total_2025, entertainment_total_2025, vacation_total_2025, groceries_total_2025, outings_total_2025, clothing_total_2025, other_total_2025, total_year_2025
FROM Data_wallet;

select * from Yearly__Expenses


INSERT INTO Yearly_Growth (person_id, year_from, year_to, total_yoy, pct_change)
SELECT person_id, 2022, 2023, total_yoy_2023_vs_2022, pct_change_2023_vs_2022
FROM Data_wallet
UNION ALL
SELECT person_id, 2023, 2024, total_yoy_2024_vs_2023, pct_change_2024_vs_2023
FROM Data_wallet
UNION ALL
SELECT person_id, 2024, 2025, total_yoy_2025_vs_2024, pct_change_2025_vs_2024
FROM Data_wallet;

select * from Yearly_Growth