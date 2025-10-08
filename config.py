"""
Database Configuration for Fee Management System
Refactored to use environment variables for security
"""

import os
import secrets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SQLITE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'fee_management.db')}"

def _should_use_sqlite() -> bool:
    """Determine whether to use SQLite or PostgreSQL based on environment"""
    if os.environ.get('USE_SQLITE', '').lower() in ('1', 'true', 'yes'):
        return True
    if os.environ.get('DATABASE_URL'):
        return False
    return True

DATABASE_URL = os.environ.get('DATABASE_URL') or DEFAULT_SQLITE_URL

SECRET_KEY = os.environ.get('SECRET_KEY', secrets.token_hex(32))
FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
IS_PRODUCTION = FLASK_ENV == 'production'

STUDENT_DEFAULT_PASSWORD = os.environ.get('STUDENT_DEFAULT_PASSWORD', 'vemuit@2008')

def print_db_info():
    print("Database Configuration:")
    print(f"  Environment: {'Production' if IS_PRODUCTION else 'Development'}")
    if DATABASE_URL.startswith('sqlite:///'):
        print(f"  Using SQLite at: {DATABASE_URL}")
    else:
        print(f"  Using PostgreSQL")
        print(f"  URL: {DATABASE_URL[:50]}...")

if __name__ == "__main__":
    print_db_info()
