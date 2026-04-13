# 🏥 DrSeba Healthcare Platform - Running with MySQL

## Quick Start (Recommended)

### Double-Click to Run
Simply **double-click** this file in the project directory:
```
RUN_WITH_MYSQL.bat
```

This will:
1. ✅ Create/activate virtual environment
2. ✅ Install all dependencies  
3. ✅ Set up MySQL database automatically
4. ✅ Apply all migrations
5. ✅ Load demo data
6. ✅ Start the development server

**The server will start on:** http://127.0.0.1:8000/

---

## Manual Setup (if preferred)

If you want to run commands manually:

### 1. Activate Virtual Environment
```bash
venv\Scripts\activate.bat
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up MySQL Database
```bash
python setup_mysql.py
```

This script will:
- Connect to MySQL root account
- Create `drseba_healthcare` database
- Create `drseba_user` account
- Configure all required privileges

**Note:** You may be prompted for the MySQL root password. Common defaults:
- No password (just press Enter)
- `root`
- `password`
- `DrsebaPwd123!@#`
- `Mafia666` (if previously set)

### 4. Run Database Migrations
```bash
python manage.py migrate
```

This creates all database tables in MySQL.

### 5. Load Demo Data
```bash
python setup_demo_data.py
```

This loads sample appointments, doctors, hospitals, and payments.

### 6. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### 7. Start Development Server
```bash
python manage.py runserver
```

The server will start at: **http://127.0.0.1:8000/**

---

## Accessing the Application

Once the server is running:

| Component | URL |
|-----------|-----|
| **Home Page** | http://127.0.0.1:8000/ |
| **Admin Panel** | http://127.0.0.1:8000/admin/ |
| **Appointments** | http://127.0.0.1:8000/appointments/ |
| **Doctors** | http://127.0.0.1:8000/doctors/ |
| **Dashboard** | http://127.0.0.1:8000/dashboard/ |

### Admin Credentials
- **Username:** admin
- **Password:** Check terminal output or reset with `python manage.py changepassword admin`

---

## Database Configuration

The project uses these MySQL credentials (in `.env`):

```ini
DB_ENGINE=django.db.backends.mysql
DB_NAME=drseba_healthcare
DB_USER=drseba_user
DB_PASSWORD=DrsebaPwd123!@#
DB_HOST=localhost
DB_PORT=3306
```

All of these are automatically configured by `setup_mysql.py`.

---

## Troubleshooting

### ❌ "Port 8000 already in use"
Use a different port:
```bash
python manage.py runserver 8001
```

### ❌ "MySQL connection failed"
1. Check if MySQL is running:
   - Windows: Search for "Services" and look for MySQL service
   - Or check: `mysql --version`

2. Try resetting MySQL root password (see MYSQL_COMPLETE_SETUP.md)

3. Or use SQLite as fallback - modify `.env`:
   ```ini
   DB_ENGINE=django.db.backends.sqlite3
   ```

### ❌ "ModuleNotFoundError"
Make sure virtual environment is activated:
```bash
venv\Scripts\activate.bat
```

### ❌ "No module named 'mysqlclient'"
Reinstall dependencies:
```bash
pip uninstall mysqlclient -y
pip install mysqlclient
```

---

## Switching Back to SQLite (Fallback)

If you experience MySQL issues, you can quickly switch to SQLite:

Edit `.env` and change:
```ini
# Old (MySQL)
DB_ENGINE=django.db.backends.mysql

# New (SQLite)
DB_ENGINE=django.db.backends.sqlite3
```

Then restart the server.

---

## Useful Commands

```bash
# Access database shell
python manage.py dbshell

# Run tests
python manage.py test

# Check system health
python manage.py check

# Create new superuser
python manage.py createsuperuser

# Reset database (WARNING: loses all data)
python manage.py flush

# Make migrations (if you modify models)
python manage.py makemigrations
python manage.py migrate
```

---

## Project Structure

```
d:\Drseba main\
├── RUN_WITH_MYSQL.bat       ← Double-click to start
├── .env                     ← Database configuration
├── manage.py                ← Django CLI
├── requirements.txt         ← Python packages
├── setup_mysql.py          ← MySQL setup script
├── setup_demo_data.py      ← Demo data loader
├── venv\                   ← Virtual environment
├── drseba\                 ← Django project settings
├── accounts\               ← User authentication
├── doctors\                ← Doctor/Hospital management
├── appointments\           ← Appointment booking
├── payments\               ← Payment processing
├── dashboards\             ← Analytics dashboards
├── templates\              ← HTML templates
└── static\                 ← CSS/JS/Images
```

---

## Files Created for MySQL Setup

- **RUN_WITH_MYSQL.bat** - One-click start script
- **run_with_mysql.py** - Advanced Python setup script
- **.env** - Database configuration file
- **MYSQL_RUN_GUIDE.md** - This guide

---

## Summary

✅ **To start the application:**
1. Double-click `RUN_WITH_MYSQL.bat` 
2. Wait for setup to complete
3. Open http://127.0.0.1:8000/ in your browser

✅ **Everything is automated:**
- Virtual environment creation
- Dependency installation
- MySQL database setup
- Database migrations
- Demo data loading
- Server startup

✅ **Server will run at:**
- http://127.0.0.1:8000/ (Main application)
- http://127.0.0.1:8000/admin/ (Admin panel)

---

## Need Help?

Check these files for more information:
- `MYSQL_COMPLETE_SETUP.md` - Detailed MySQL setup guide
- `DATABASE_QUICK_REFERENCE.md` - Database operations
- `README.md` - Project overview
- `DESIGN_SYSTEM.md` - Architecture details

---

**Status:** ✅ **READY TO RUN!**

Simply double-click `RUN_WITH_MYSQL.bat` to start! 🚀
