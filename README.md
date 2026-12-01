<div align="center">

# 🚀 Django Modern Blogging System

[![Django Version](https://img.shields.io/badge/Django-5.1+-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python Version](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-Yes-green.svg?style=for-the-badge)](#)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=for-the-badge)](https://github.com/Nayan0223/Django-Blogging-System/pulls)

<p align="center">
  <strong>A full-featured, responsive, and production-ready Blogging & Content Management Web Application built with Django, CKEditor, and modern responsive UI.</strong>
</p>

<p align="center">
  <a href="#-key-features">Key Features</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-project-structure">Project Structure</a> •
  <a href="#-custom-admin-dashboard">Admin Dashboard</a> •
  <a href="#-configuration">Configuration</a> •
  <a href="#-roadmap">Roadmap</a>
</p>

---

</div>

## 📖 Overview

The **Django Blogging System** is an end-to-end blogging and publication platform designed for content creators, writers, and digital publications. It combines an intuitive reader-facing web portal, a rich creator dashboard, automated newsletter dispatching, threaded comments, and a custom super-admin moderation suite.

Whether managing a personal blog, a multi-author publication, or a tech community portal, this platform delivers enterprise-grade features with a clean, modern aesthetic.

---

## ✨ Key Features

### ✍️ Content & Editorial Suite
* **Rich Text Editing (CKEditor)**: Format articles with headers, rich text styling, code blocks, lists, quotes, and embedded assets.
* **Category & Tagging System**: Organize posts seamlessly using dynamic categories and tags powered by `django-taggit`.
* **Cover Image & Media Uploads**: High-resolution image upload support with automatic thumbnail and media management via `Pillow`.
* **Drafts & Publishing Control**: Save articles as drafts or publish instantly to live readers.
* **Post View Counter & Likes**: Track readership metrics and allow registered users to like/unlike posts in real time.

### 🛡️ Custom Admin & Moderation Panel
* **Dedicated Custom Admin Portal**: Clean, modern dashboard built outside standard Django admin (`/admin-dashboard/`).
* **User Management**: Add, edit, deactivate, or assign staff/superuser roles directly from the UI.
* **Post Control**: Instant approval workflow and one-click unpublish capabilities.
* **Comment Moderation**: Review, approve, or delete comments and guest interactions.
* **Category & Tag Hub**: Manage and clean up taxonomies and categories with ease.
* **Subscribers Hub**: View and manage all newsletter subscribers in a single dashboard.

### 💬 Community & Engagement
* **Threaded Commenting**: Nested reply system supporting multi-level discussions.
* **Guest & User Comments**: Authenticated user comments and guest commenting with email validation.
* **Automated Email Newsletters**: Auto-broadcasts email alerts to all newsletter subscribers whenever a new post is published (via Django `post_save` signals).
* **Interactive Image Gallery**: Dedicated visual showcase displaying article media and galleries.

### 👤 User Accounts & Profiles
* **Secure Authentication**: User registration, login, logout, and password management.
* **Creator Public Profiles**: Author bio, avatar, website URL, and social links (GitHub, LinkedIn, Twitter/X).
* **Personal Dashboard**: Track your authored posts, view counts, and discussion history.

---

## 🛠️ Tech Stack

<div align="center">

| Area | Technologies / Libraries |
| :--- | :--- |
| **Backend Framework** | ![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white) **Django 5.x** |
| **Programming Language**| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) **Python 3.10+** |
| **Database** | ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) **SQLite3** (Production ready for PostgreSQL / MySQL) |
| **Frontend & UI** | ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white) ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) **HTML5, Custom Modern CSS, Vanilla JS** |
| **Typography & Icons** | ![FontAwesome](https://img.shields.io/badge/Font_Awesome-528DD7?style=flat-square&logo=fontawesome&logoColor=white) **FontAwesome 6**, **Plus Jakarta Sans**, **Inter** |
| **Rich Text Editor** | **django-ckeditor (6.7+)** |
| **Tagging Engine** | **django-taggit (5.0+)** |
| **Image Processing** | **Pillow (10.0+)** |
| **Mailing System** | **Django Core Mail & Signals Engine** |

</div>

---

## 📂 Project Structure

```text
blogging_system/
├── blogging_system/          # Core Django project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Installed apps, templates, media, email settings
│   ├── urls.py               # Main URL router & media file routing
│   └── wsgi.py
├── myapp/                    # Core Blog & Admin Application
│   ├── admin.py              # Standard Django Admin registrations
│   ├── apps.py               # App configuration
│   ├── forms.py              # Forms for Posts, Comments, Users, Profiles & CKEditor
│   ├── models.py             # Post, Category, Comment, UserProfile, Subscriber models
│   ├── urls.py               # Application route definitions
│   ├── views.py              # Business logic, public views, dashboard & admin views
│   ├── static/               # Static assets
│   │   ├── css/style.css     # Modern responsive styling & admin theme
│   │   └── js/               # Interactive frontend scripts
│   └── templates/            # Modular Django Templates
│       ├── base.html         # Base template with responsive navbar & footer
│       ├── auth/             # Login, register, authentication pages
│       ├── blog/             # Post details, home, category, gallery, tags
│       ├── custom_admin/     # Custom super-admin moderation interface
│       ├── dashboard/        # Author & user creator dashboard
│       └── includes/         # Reusable template components (navbars, cards)
├── media/                    # User uploaded blog images & avatars
├── manage.py                 # Django CLI management utility
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

---

## ⚡ Quick Start

Follow these steps to get the project up and running locally.

### 1. Prerequisites
Ensure you have the following installed on your machine:
- **Python 3.10+** ([Download Python](https://www.python.org/downloads/))
- **Git** ([Download Git](https://git-scm.com/))
- **pip** (Python package installer)

### 2. Clone the Repository
```bash
git clone https://github.com/Nayan0223/Django-Blogging-System.git
cd Django-Blogging-System
```

### 3. Create & Activate Virtual Environment

* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

* **Windows:**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate
  ```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser / Admin Account
```bash
python manage.py createsuperuser
```
> Follow the interactive prompts to enter your username, email, and password.

### 7. Run the Development Server
```bash
python manage.py runserver
```

Open your browser and visit:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🎛️ Routes & Portals

| Portal | URL Path | Description | Access |
| :--- | :--- | :--- | :--- |
| **Home Page** | `/` | Featured articles, recent posts, categories, newsletter bar | Public |
| **All Articles** | `/posts/` | Grid view of all published articles | Public |
| **Post Detail** | `/post/<id>/` | Full article view, view counter, like button, comment thread | Public |
| **Image Gallery** | `/gallery/` | Visual media showcase across all blog posts | Public |
| **Search** | `/search/?q=keyword` | Search posts by title or content | Public |
| **Categories & Tags** | `/category/<name>/`, `/tag/<slug>/` | Filter articles by category or tag | Public |
| **User Dashboard** | `/dashboard/` | Manage your posts, comments, profile, and stats | Registered Users |
| **Create Post** | `/create-post/` | CKEditor post creator with media & tag inputs | Registered Users |
| **Custom Admin** | `/admin-dashboard/` | Full custom moderation suite & analytics | Staff / Superuser |
| **Django Admin** | `/admin/` | Default Django administrative interface | Superuser |

---

## ⚙️ Configuration & Environment

### 📧 Email & Automated Newsletter Dispatch
By default, the application is configured to use the **Console Email Backend** for easy local development (emails are logged to the server terminal):

```python
# blogging_system/settings.py
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'Blogging System <no-reply@myblog.com>'
```

To enable live email delivery via **Gmail SMTP** or any SMTP provider, update `blogging_system/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-gmail-app-password'  # Generate via Google Account > Security > App Passwords
DEFAULT_FROM_EMAIL = 'Blogging System <your-email@gmail.com>'
```

### 🖼️ Media Files
Uploaded images (profile pictures and post headers) are stored in the `/media/` folder and served dynamically during development via `django.conf.urls.static`.

---

## 🔐 Admin Password Recovery

If you ever need to reset an admin or user password, run:
```bash
python manage.py changepassword <username>
```
*Example:*
```bash
python manage.py changepassword admin
```

---

## 🗺️ Roadmap & Future Enhancements

- [ ] 🌓 Light / Dark mode toggle with persistent state
- [ ] ⚡ REST API endpoints using **Django REST Framework (DRF)**
- [ ] 🔑 Social Authentication (Google, GitHub OAuth via `django-allauth`)
- [ ] 🐳 Docker & `docker-compose` containerization setup
- [ ] 📈 Advanced reader analytics (reading time estimates, charts)
- [ ] 📑 Article bookmarking and reading lists for users

---

## 🤝 Contributing

Contributions are what make the open-source community an incredible place to learn, inspire, and create. Any contributions you make are **greatly appreciated**!

1. **Fork** the repository
2. **Create** your feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

---

## 📝 License

Distributed under the **MIT License**. See `LICENSE` for more details.

---

## 👨‍💻 Author & Connect

**Nayan Bharodiya**
- GitHub: [@Nayan0223](https://github.com/Nayan0223)
- Project Repository: [Django-Blogging-System](https://github.com/Nayan0223/Django-Blogging-System)

<div align="center">

⭐ **If you find this project helpful, please consider giving it a star on GitHub!** ⭐

</div>
