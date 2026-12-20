# ATF To-Do List

A responsive, multi-user To-Do List web application built with Python, Flask, and PostgreSQL. Users can register, log in, create multiple task lists, manage their tasks, and keep their data private.

## Live Application

**Live Demo:** https://atf-todo-list-tt5j.onrender.com

## Features

- User registration and login.
- Secure password hashing.
- Individual user accounts and private task lists.
- Create, view, rename, and delete task lists.
- Add, edit, complete, and delete tasks.
- Display outstanding task counts.
- Persistent database storage using PostgreSQL.
- Server-side ownership checks to prevent users accessing other users' data.
- CSRF protection on forms.
- Responsive web interface.
- HTTPS deployment.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Flask-Login | User authentication |
| Flask-SQLAlchemy | Database integration |
| PostgreSQL | Production database |
| SQLite | Optional local development database |
| HTML, CSS, JavaScript | Frontend |
| Gunicorn | Production WSGI server |
| Render | Application hosting and deployment |
| Git and GitHub | Version control and source code hosting |

## Project Structure

```text
atf-todo-list/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── templates/
│   └── static/
│       ├── css/
│       └── js/
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/levyjumamasinde-cmd/atf-todo-list.git
cd atf-todo-list
```

### 2. Create and activate a virtual environment

On Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Add the generated key to `.env`:

```env
SECRET_KEY=your-generated-secret-key
DATABASE_URL=sqlite:///todo.db
```

For PostgreSQL development, replace the SQLite URL with your PostgreSQL connection URL.

**Never commit your `.env` file or expose database credentials.**

### 5. Run the application

```bash
python run.py
```

Open:

http://127.0.0.1:5000

## Deployment

The application is deployed on Render.

Production configuration:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn run:app`
- Database: PostgreSQL

Configure these environment variables in the Render Web Service:

| Variable | Description |
|---|---|
| `SECRET_KEY` | Secret key used by Flask |
| `DATABASE_URL` | PostgreSQL connection URL |
| `RENDER` | Set to `true` for secure production cookies |

## Security and Data Privacy

- Passwords are stored as secure password hashes.
- Login is required before accessing personal task lists.
- Database queries restrict list access to the authenticated owner.
- Task operations verify ownership through the associated list.
- Forms are protected against CSRF attacks.
- Production sessions use secure cookie settings over HTTPS.

## Testing

The application can be tested by:

1. Registering two separate user accounts.
2. Creating task lists under each account.
3. Confirming that each user sees only their own lists.
4. Adding, editing, completing, and deleting tasks.
5. Logging out and back in to verify data persistence.
6. Attempting to access another user's list to verify access restrictions.

## Author

**Levy Juma Masinde**

GitHub: https://github.com/levyjumamasinde-cmd

---

Built as an ATF warm-up project to practise full-stack web development, authentication, database integration, application security, and deployment.