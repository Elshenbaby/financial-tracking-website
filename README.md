# Personal Finance Tracker

A web application for tracking personal income and expenses, helping individuals manage their finances better.

## Features

- **User Authentication**: Secure sign up and login system
- **Transaction Tracking**: Record income and expenses
- **Category Management**: Organize transactions by categories
- **Personalized Dashboard**: View financial overview and analytics
- **Monthly Reports**: Track spending patterns over time
- **Budget Planning**: Set and monitor budgets
- **Power BI Integration**: Advanced data visualizations

## Tech Stack

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: SQLite (development)
- **Python**: 3.8+

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create a superuser:
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Open your browser and navigate to `http://127.0.0.1:8000/`

## Project Structure

```
finance_tracker/
├── finance_tracker/     # Project settings
├── tracker/            # Main application
│   ├── models.py      # Database models
│   ├── views.py       # View functions
│   ├── urls.py        # URL routing
│   └── templates/     # HTML templates
├── static/            # CSS, JS, images
├── manage.py          # Django management script
└── requirements.txt   # Python dependencies
```

## Usage

1. **Sign Up**: Create a new account
2. **Add Transactions**: Record your income and expenses
3. **View Dashboard**: See your financial overview
4. **Analyze Spending**: Review monthly reports and insights
5. **Set Budgets**: Plan and track your spending limits

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.
