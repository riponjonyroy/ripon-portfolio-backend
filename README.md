# Ripon Jony Roy — Portfolio Backend

> **Django REST Framework API** powering [riponjonyroy.dev](https://riponjonyroy.dev) — a personal portfolio and blog for a DevSecOps Engineer with 18+ years of enterprise cloud and infrastructure experience.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [API Reference](#api-reference)
- [Local Setup](#local-setup)
- [Environment Variables](#environment-variables)
- [Database Seeding](#database-seeding)
- [Running Tests](#running-tests)
- [Project Structure](#project-structure)
- [Author](#author)

---

## Overview

This is the backend service for Ripon Jony Roy's personal portfolio. It exposes a **read-only JSON API** for portfolio data (skills, projects, work experience, certifications), a **full CRUD blog** with categories and tags, and a **POST-only contact endpoint**.

Built as a clean, production-ready Django REST Framework project — suitable for pairing with any frontend (React, Next.js, Vue, etc.) via CORS.

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                   Django REST API                    │
│                                                     │
│  ┌────────────┐  ┌────────┐  ┌───────────────────┐  │
│  │ portfolio  │  │  blog  │  │      contact      │  │
│  │            │  │        │  │                   │  │
│  │ Skills     │  │ Posts  │  │ ContactMessage    │  │
│  │ Projects   │  │ Cats   │  │ (POST only)       │  │
│  │ Experience │  │ Tags   │  │                   │  │
│  │ Certs      │  │        │  │                   │  │
│  └────────────┘  └────────┘  └───────────────────┘  │
│                                                     │
│           SQLite (dev) / PostgreSQL (prod)          │
└─────────────────────────────────────────────────────┘
```

**Three Django apps:**

| App | Responsibility |
|-----|----------------|
| `portfolio` | Skills, Projects, Work Experience, Certifications — read-only API |
| `blog` | Posts, Categories, Tags — full CRUD via admin, public read API |
| `contact` | Contact form submissions — POST only, stored in DB |

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.13 |
| Framework | Django 6.1 |
| API | Django REST Framework 3.18 |
| CORS | django-cors-headers 4.9 |
| Config | django-environ 0.14 |
| Images | Pillow 12.3 |
| Database | SQLite (dev) · PostgreSQL (prod-ready) |

---

## API Reference

Base URL: `http://127.0.0.1:8000/api/`

All list endpoints support page-based pagination (`?page=N`, default page size: 10).

### Portfolio

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/skills/` | List all skills |
| `GET` | `/api/skills/{id}/` | Skill detail |
| `GET` | `/api/projects/` | List all projects |
| `GET` | `/api/projects/{id}/` | Project detail |
| `GET` | `/api/experience/` | List all work experience entries |
| `GET` | `/api/experience/{id}/` | Experience detail |
| `GET` | `/api/certifications/` | List all certifications |
| `GET` | `/api/certifications/{id}/` | Certification detail |

### Blog

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/posts/` | List published blog posts |
| `GET` | `/api/posts/{slug}/` | Blog post detail (lookup by slug) |
| `GET` | `/api/categories/` | List blog categories |
| `GET` | `/api/categories/{id}/` | Category detail |
| `GET` | `/api/tags/` | List blog tags |
| `GET` | `/api/tags/{id}/` | Tag detail |

### Contact

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/contact/` | Submit a contact form message |

**Contact payload:**
```json
{
  "name": "Jane Smith",
  "email": "jane@example.com",
  "message": "Hello, I'd like to get in touch."
}
```

### Example response — `/api/experience/`

```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "DevSecOps Engineer",
      "company": "World Vision International",
      "location": "Bangladesh",
      "start_date": "2026-03-01",
      "end_date": null,
      "description": "...",
      "order": 1
    }
  ]
}
```

---

## Local Setup

### Prerequisites

- Python 3.11+
- `pip`
- (Optional) PostgreSQL if not using SQLite

### 1. Clone

```bash
git clone https://github.com/ripon-jony-roy/ripon-portfolio-backend.git
cd ripon-portfolio-backend
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` with your values (see [Environment Variables](#environment-variables) below).

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Seed portfolio data

Loads Ripon's real skills, work experience, and certifications. Safe to run multiple times (idempotent).

```bash
python manage.py seed_portfolio
```

### 7. (Optional) Create a superuser

Gives access to the Django admin panel at `/admin/`.

```bash
python manage.py createsuperuser
```

### 8. Start the dev server

```bash
python manage.py runserver
```

- API: http://127.0.0.1:8000/api/
- Admin: http://127.0.0.1:8000/admin/

---

## Environment Variables

Copy `.env.example` to `.env` and fill in the values:

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | `your-secret-key-here` |
| `DEBUG` | Enable debug mode | `True` |
| `ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` |
| `DATABASE_URL` | Database connection string | `sqlite:///db.sqlite3` |

For production, also set:
- `DEBUG=False`
- `DATABASE_URL=postgres://user:pass@host:5432/dbname`
- Add your domain to `ALLOWED_HOSTS`
- Configure `CORS_ALLOWED_ORIGINS` in `settings.py` for your frontend domain

---

## Database Seeding

The `seed_portfolio` management command populates:

- **12 skills** — AWS, Azure, DevSecOps, Terraform, Azure DevOps, Microsoft 365, Docker, Kubernetes, Python, CI/CD, ITIL, CCNA
- **Work experience** — All roles at World Vision International and Baridhara Mohila Somobay Somity Ltd
- **Certifications** — ITIL Foundation, IASSC Yellow Belt, CCNA, AWS Cloud Practitioner Essentials

```bash
python manage.py seed_portfolio
```

---

## Running Tests

```bash
python manage.py test
```

22 tests covering portfolio endpoints, blog endpoints, and contact form validation. All should pass against a fresh SQLite database.

---

## Project Structure

```
ripon-portfolio-backend/
│
├── config/                   # Django project settings
│   ├── settings.py
│   ├── settings_test.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── portfolio/                # Skills, Projects, Experience, Certifications
│   ├── management/
│   │   └── commands/
│   │       └── seed_portfolio.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── blog/                     # Blog posts, categories, tags
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── contact/                  # Contact form endpoint
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Author

**Ripon Jony Roy**
DevSecOps Engineer | Cloud Infrastructure Specialist

18+ years of enterprise IT experience across Azure, AWS, Microsoft 365, CI/CD, and IT service management — currently at World Vision International.

| | |
|--|--|
| 📧 Email | riponemmanuel@gmail.com |
| 💼 LinkedIn | [linkedin.com/in/ripon-jony-roy-85248655](https://linkedin.com/in/ripon-jony-roy-85248655) |
| 🌍 Location | Bangladesh |

---

*Built with Django REST Framework · MIT License*
