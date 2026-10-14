# Ripon Jony Roy — Portfolio Backend

Django REST Framework API backend for Ripon Jony Roy's personal portfolio and blog.

---

## About

Built with **Django 6** and **Django REST Framework**, this backend exposes a read-only JSON API for the portfolio's skills, projects, work experience, and certifications, plus a full CRUD blog with categories and tags, and a POST-only contact endpoint.

---

## Local Setup

### 1. Clone the repository

```bash
git clone <your-repo-url> ripon-portfolio-backend
cd ripon-portfolio-backend
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example and edit as needed:

```bash
cp .env.example .env
```

Edit `.env` (see Environment Variables table below).

### 5. Run database migrations

```bash
python manage.py migrate
```

### 6. Seed portfolio data (Ripon's real data)

```bash
python manage.py seed_portfolio
```

### 7. Create a superuser (optional — for admin panel)

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

The API is available at: **http://127.0.0.1:8000/api/**  
The admin panel is at: **http://127.0.0.1:8000/admin/**

---

## Running Tests

```bash
python manage.py test
```

All 22 tests should pass.

---

## API Endpoint Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/skills/` | List all skills |
| GET | `/api/skills/{id}/` | Skill detail |
| GET | `/api/projects/` | List all projects |
| GET | `/api/projects/{id}/` | Project detail |
| GET | `/api/experience/` | List all work experience |
| GET | `/api/experience/{id}/` | Experience detail |
| GET | `/api/certifications/` | List all certifications |
| GET | `/api/certifications/{id}/` | Certification detail |
| GET | `/api/posts/` | List published blog posts |
| GET | `/api/posts/{slug}/` | Blog post detail (by slug) |
| GET | `/api/categories/` | List blog categories |
| GET | `/api/categories/{id}/` | Category detail |
| GET | `/api/tags/` | List blog tags |
| GET | `/api/tags/{id}/` | Tag detail |
| POST | `/api/contact/` | Submit a contact form message |

All list endpoints support pagination (`?page=N`). Default page size: 10.

---

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | `s@ayw_o01)...` |
| `DEBUG` | Enable debug mode | `True` |
| `ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` |
| `DATABASE_URL` | Database connection URL | `sqlite:///db.sqlite3` |

---

## Tech Stack

- **Python** 3.13
- **Django** 6.1
- **Django REST Framework** 3.18
- **django-cors-headers** 4.9
- **django-environ** 0.14
- **Pillow** 12.3

---

## Author

**Ripon Jony Roy**  
DevSecOps Engineer | Cloud Infrastructure Specialist  
18+ years of enterprise IT, cloud, and cybersecurity experience  

- Email: riponemmanuel@gmail.com  
- LinkedIn: https://linkedin.com/in/ripon-jony-roy-85248655  
