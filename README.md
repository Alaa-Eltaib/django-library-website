# Horizon Library — Django Book Catalog Website

A simple, responsive library/book-catalog website built with Django, Django
Templates, Bootstrap 5, and the Django ORM/Admin — no React/Vue/Angular,
no DRF, no external APIs.

## Features

- **Home page** — library name, intro, featured books, category shortcuts.
- **Books page** — title, author, description, price (optional), cover image,
  category, with category filtering and a title search box.
- **Book detail page** — full book info + related titles from the same category.
- **Contact page** — address, phone, email, opening hours, and a working
  contact form (submissions are stored in the database and viewable in admin).
- **Django Admin** — full CRUD for Categories and Books (add/edit/delete,
  filter, search, inline "featured" toggle).

## Tech stack

Python, Django, HTML, CSS, Bootstrap 5, Django Templates, Django ORM, Django Admin.
Database: SQLite by default (a PostgreSQL config is included, commented out,
in `library_site/settings.py`).

## Project structure

```
library_site/
├── manage.py
├── requirements.txt
├── library_site/          # project settings, urls, wsgi/asgi
└── catalog/                # the app: models, views, forms, admin, templates
    ├── models.py           # Category, Book, ContactMessage
    ├── views.py            # home, book_list, book_detail, contact
    ├── forms.py            # ContactForm
    ├── admin.py
    ├── templates/catalog/  # base.html, home.html, book_list.html, ...
    ├── static/catalog/css/style.css
    └── management/commands/seed_data.py   # optional sample-data loader
```

## Setup instructions

1. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate       # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create an admin user**
   ```bash
   python manage.py createsuperuser
   ```

5. **(Optional) Load sample books/categories**
   ```bash
   python manage.py seed_data
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```
   Visit `http://127.0.0.1:8000/` for the site and
   `http://127.0.0.1:8000/admin/` to manage content.

## Switching to PostgreSQL

Open `library_site/settings.py`, comment out the SQLite `DATABASES` block,
uncomment the PostgreSQL block, fill in your credentials, then:

```bash
pip install psycopg2-binary
python manage.py migrate
```

## Customizing site info

Library name, address, phone, email, and opening hours are set as constants
at the bottom of `library_site/settings.py` (`SITE_NAME`, `SITE_ADDRESS`,
`SITE_PHONE`, `SITE_EMAIL`, `SITE_HOURS`) and are available in every
template automatically via a context processor.

## Notes

- Cover images are uploaded to `media/covers/` and served automatically in
  `DEBUG` mode. Configure a real media host (S3, etc.) before deploying.
- The contact form uses Django's console email backend for demo purposes —
  swap `EMAIL_BACKEND` in settings for a real SMTP backend in production, or
  simply rely on the stored `ContactMessage` records visible in Admin.
- Remember to set `DEBUG = False`, a real `SECRET_KEY`, and proper
  `ALLOWED_HOSTS` before deploying.
