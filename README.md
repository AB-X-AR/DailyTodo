# Daily TODO

A clean, brutalist-styled personal task management web application built with **Django**. Each user has a private, authenticated workspace to create, edit, complete, and manage their daily tasks securely.

<img width="1524" height="906" alt="image" src="https://github.com/user-attachments/assets/01cee9dc-a7f8-4792-b0a3-e0f0a26f2bc7" />


---

## Features

- **User Authentication & Data Isolation:** Full login/registration support where every task is strictly tied to its owner (`user=request.user`), preventing unauthorized viewing, editing, or deletion.
- **Task Lifecycle Management:**
  - **Create Tasks:** Quickly add new daily tasks.
  - **Edit Tasks:** Update existing task titles via pre-filled forms.
  - **Status Toggling (`IN` ↔ `CO`):** Mark incomplete (`IN`) tasks as complete (`CO`), and view all completed tasks on a dedicated archive page where clicking any item moves it back to incomplete.
  - **Secure Deletion:** Inline CSRF-protected `POST` deletion with confirmation prompts.
- **Security Hardened:** Enforces `@login_required`, `@require_POST` on all state-changing actions, CSRF protection, and object-level ownership checks (`get_object_or_404(..., user=request.user)`).

---

## Tech Stack

- **Backend:** Python 3.14, Django 6.1
- **Frontend:** HTML5, CSS3 (Brutalist UI), Django Templates
- **Database:** SQLite (default development database)

---

## Project Structure

```text
EverydayTODO/
└── dailytodo/
    ├── manage.py
    ├── dailytodo/          # Project settings & root URL configuration
    │   ├── settings.py
    │   └── urls.py
    └── daytoday/           # Core Todo application
        ├── migrations/
        ├── templates/
        │   └── daytoday/
        │       ├── base.html
        │       ├── home.html
        │       ├── edittodo.html
        │       └── completedtodo.html
        ├── forms.py
        ├── models.py
        ├── urls.py
        └── views.py
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd EverydayTODO/dailytodo
```

### 2. Create & Activate a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # On Linux/macOS
# venv\Scripts\activate         # On Windows
```

### 3. Install Dependencies
```bash
pip install django
```
*(Or run `pip install -r requirements.txt` if you have a requirements file generated.)*

### 4. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```
Open your browser and visit: `http://127.0.0`

---

## URL Endpoints Overview

| Route | View | Method | Description |
| :--- | :--- | :--- | :--- |
| `/` | `home` | `GET` / `POST` | Displays active (`IN`) tasks and handles task creation. |
| `/todo_update/<int:pk>/` | `todo_update` | `GET` / `POST` | Opens edit form and updates a task owned by the user. |
| `/todo_complete/<int:pk>/` | `todo_complete` | `POST` | Changes task status from `IN` to `CO`. |
| `/todo_completed/` | `completed_todos` | `GET` | Lists all completed (`CO`) tasks for the user. |
| `/todo_incomplete/<int:pk>/` | `todo_incomplete` | `POST` | Reverts a completed task from `CO` back to `IN`. |
| `/todo_delete/<int:pk>/` | `todo_delete` | `POST` | Permanently deletes a task owned by the user. |

---

## License

This project is open-source and available under the [MIT License](LICENSE).
