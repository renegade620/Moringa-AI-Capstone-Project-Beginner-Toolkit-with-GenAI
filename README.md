# Django Beginner's Toolkit: Building Your First Todo App

**A complete guide to learning Django using AI prompts & building a working project from scratch.**

---

## Project Overview

### Technology Chosen:
**Django** - A Python web framework for building scalable web applications.

### Why Django?
- **Rapid Development**: Built-in admin panel, ORM, authentication—zero boilerplate for common tasks
- **Batteries Included**: Unlike Flask, Django includes security, forms validation, migrations, and more
- **Battle-Tested**: Powers Instagram, Pinterest, Spotify—proven at massive scale
- **Perfect for Learning**: Opinionated structure forces best practices while you're learning

### End Goal
Build a **fully functional Todo application** that demonstrates Django's core concepts:
- **Models**: Database schema design
- **Views**: Business logic & request handling
- **Templates**: HTML rendering with Django tags
- **Forms**: User input validation
- **Admin Interface**: Built-in management panel
- **URLs**: Routing & URL patterns

---

## What is Django?

Django is a **Model-Template-View (MTV)** framework that handles the entire web application lifecycle:

```
User Request
    ↓
URL Router → View (your code) → Model (database) → Template (HTML)
    ↓
HTML Response
```

**Key Differences from other frameworks:**
- **vs Flask**: Django is batteries-included; Flask requires you to add everything
- **vs FastAPI**: Django focuses on traditional web apps; FastAPI excels at APIs
- **Learn Once, Use Everywhere**: Same patterns apply whether you're building a blog or social network

---

## System Requirements

| Requirement | Details |
|-------------|---------|
| **OS** | Linux, macOS, or Windows |
| **Python** | 3.8 or higher |
| **Editor** | VS Code, PyCharm, or any text editor |
| **Browser** | Chrome, Firefox, Safari (for testing) |
| **Command Line** | Terminal (bash/zsh) or PowerShell |

**Verify Python Installation:**
```bash
python --version
```

---

##  Installation & Setup Instructions

### Step 1: Create a Project Folder

```bash
mkdir [folder-name]
cd [folder-name]
```

### Step 2: Create a Virtual Environment

A virtual environment isolates your project dependencies from your system Python.

```bash
python -m venv django-venv
```

**Activate it:**

**Linux/macOS:**
```bash
source django-venv/bin/activate
```

**Windows:**
```bash
django-venv\Scripts\activate
```

You should see `(django-venv)` or whichever name given at the start of your terminal prompt.

### Step 3: Install Django

```bash
pip install django
```

**Verify:**
```bash
django-admin --version
```

### Step 4: Create a Django Project

```bash
django-admin startproject todoproject .
```

This creates:
- `todoproject/` - Project configuration folder
- `manage.py` - Your command-line tool for Django

### Step 5: Create a Django App

```bash
python manage.py startapp todos
```

### Step 6: Register the App

Edit `todoproject/settings.py` and add `'todos'` to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'todos',  # ← ADD THIS
]
```

---

## 💡 Minimal Working Example: Todo App

### What This App Does

You'll build a todo application with:
- ✅ CREATE todos (with title & description)
- ✅ READ todos (view all with status)
- ✅ UPDATE todos (mark complete/incomplete)
- ✅ DELETE todos (remove items)
- ✅ Auto-generated Admin Panel (manage todos without code)

### Architecture Overview

```
todoproject/
├── manage.py                    # Django CLI
├── todoproject/
│   ├── settings.py             # Project config
│   └── urls.py                 # Main routes
├── todos/
│   ├── models.py               # Todo database schema
│   ├── views.py                # Business logic (CRUD)
│   ├── urls.py                 # Todo app routes
│   ├── forms.py                # Form validation
│   ├── admin.py                # Admin interface
│   ├── templates/todos/
│   │   ├── todo_list.html      # Display todos
│   │   └── todo_form.html      # Create/edit form
│   └── migrations/             # Database version control
└── db.sqlite3                  # Database
```

---

## 🔧 Building the Todo App: Step-by-Step

### Part 1: Define the Todo Model

**File:** `todos/models.py`

```python
from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']  # Newest first
```

**What this teaches:**
- `CharField`: Short text field (database stores max 200 chars)
- `TextField`: Long text (no character limit)
- `BooleanField`: True/False value
- `DateTimeField`: Auto-timestamp when created
- `__str__()`: Human-readable representation
- `Meta.ordering`: Default sort direction

### Part 2: Create Database Tables (Migrations)

```bash
python manage.py makemigrations
python manage.py migrate
```

**What this does:**
- `makemigrations`: Creates migration files (Python files describing schema changes)
- `migrate`: Applies migrations to the database

---

### Part 3: Create Views (Business Logic)

**File:** `todos/views.py`

```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from .forms import TodoForm

def todo_list(request):
    """Display all todos"""
    todos = Todo.objects.all()
    return render(request, 'todos/todo_list.html', {'todos': todos})

def todo_create(request):
    """Create a new todo"""
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TodoForm()
    return render(request, 'todos/todo_form.html', {'form': form})

def todo_toggle(request, pk):
    """Mark todo as complete/incomplete"""
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    return redirect('todo_list')

def todo_delete(request, pk):
    """Delete a todo"""
    todo = get_object_or_404(Todo, pk=pk)
    todo.delete()
    return redirect('todo_list')
```

**What this teaches:**
- `todo_list()`: Fetch data from database, render template
- `todo_create()`: Handle both GET (show form) and POST (save data)
- `todo_toggle()`: Find one object, update it, save
- `todo_delete()`: Find one object, delete it
- `get_object_or_404()`: Safe way to fetch or error if not found

---

### Part 4: Create a Form for Validation

**File:** `todos/forms.py` (create this file)

```python
from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter todo title',
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Enter description (optional)',
                'class': 'form-control',
                'rows': 3
            }),
        }
```

**What this teaches:**
- `ModelForm`: Automatically creates form from model fields
- Built-in CSRF protection (security)
- HTML rendering with custom attributes

---

### Part 5: Define URL Routes

**File:** `todos/urls.py` (create this file)

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('create/', views.todo_create, name='todo_create'),
    path('<int:pk>/toggle/', views.todo_toggle, name='todo_toggle'),
    path('<int:pk>/delete/', views.todo_delete, name='todo_delete'),
]
```

**Important:** Use `<int:pk>` not `<ink:pk>` (see Common Errors below)

**Now register in main project URLs:**

**File:** `todoproject/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('todos/', include('todos.urls')),  # ADD THIS
]
```

**What this teaches:**
- URL patterns map to view functions
- `<int:pk>`: Captures integer ID from URL
- `name='todo_list'`: Named URL for reverse lookups in templates/redirects

---

### Part 6: Create HTML Templates

**Create folder structure:**
```bash
mkdir -p todos/templates/todos
```

**File:** `todos/templates/todos/todo_list.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Todo List</title>
    <style>
        body { font-family: Arial; max-width: 600px; margin: 50px auto; }
        .todo { padding: 10px; border: 1px solid #ddd; margin: 10px 0; }
        .completed { text-decoration: line-through; color: #999; }
        button { padding: 5px 10px; margin: 0 5px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>📝 My Todo List</h1>
    
    <a href="{% url 'todo_create' %}">
        <button>+ Add New Todo</button>
    </a>
    
    {% if todos %}
        {% for todo in todos %}
            <div class="todo {% if todo.completed %}completed{% endif %}">
                <h3>{{ todo.title }}</h3>
                <p>{{ todo.description }}</p>
                <small>Created: {{ todo.created_at|date:"M d, Y" }}</small>
                
                <br><br>
                
                <a href="{% url 'todo_toggle' todo.pk %}">
                    <button>{% if todo.completed %}✓ Done{% else %}○ Mark Done{% endif %}</button>
                </a>
                
                <a href="{% url 'todo_delete' todo.pk %}">
                    <button style="background-color: #ff6b6b; color: white;">Delete</button>
                </a>
            </div>
        {% endfor %}
    {% else %}
        <p>No todos yet. <a href="{% url 'todo_create' %}">Create one!</a></p>
    {% endif %}
</body>
</html>
```

**What this teaches:**
- `{% %}`: Django template tags for logic
- `{{ }}`: Output variables
- `{% url %}`: Reverse lookup (convert URL name to path)
- `{% for %}`: Loop through data
- `{% if %}`: Conditionals
- Filters like `|date:"M d, Y"`

**File:** `todos/templates/todos/todo_form.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>Create Todo</title>
    <style>
        body { font-family: Arial; max-width: 600px; margin: 50px auto; }
        form { display: flex; flex-direction: column; }
        input, textarea { padding: 10px; margin: 10px 0; font-size: 16px; }
        button { padding: 10px; background-color: #4CAF50; color: white; border: none; cursor: pointer; }
        button:hover { background-color: #45a049; }
    </style>
</head>
<body>
    <h1>Create a New Todo</h1>
    
    <form method="post">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Save Todo</button>
    </form>
    
    <a href="{% url 'todo_list' %}">Back to list</a>
</body>
</html>
```

---

### Part 7: Register Model in Admin

**File:** `todos/admin.py`

```python
from django.contrib import admin
from .models import Todo

admin.site.register(Todo)
```

Just 3 lines gives you a full CRUD interface!

---

### Part 8: Create Superuser & Run Server

**Create admin account:**
```bash
python manage.py createsuperuser
```

**Run the development server:**
```bash
python manage.py runserver
```

**Visit in browser:**
- App: `http://127.0.0.1:8000/todos/`
- Admin: `http://127.0.0.1:8000/admin/`

---

## AI Prompt Journal: Prompts That Helped You Learn

### Prompt 1: Understanding Django Architecture
**Used for:** Learning what MTV means and how Django works

**Prompt:**
```
"Explain Django's MTV (Model-Template-View) architecture. 
How does it compare to MVC? Give a simple example with a todo app."
```

**What I Learned:**
- Django doesn't use Controller; View acts like Controller
- Models define database schema declaratively
- Templates render HTML with Python logic
- **Productivity Boost:** Understanding MTV helped me structure the Todo app correctly from the start

---

### Prompt 2: Django ORM vs Raw SQL
**Used for:** Understanding why we use Django ORM

**Prompt:**
```
"Why should I use Django ORM instead of writing raw SQL? 
Show me examples with a Todo model."
```

**What I Learned:**
- ORM prevents SQL injection automatically
- Same Python code works across databases (PostgreSQL, MySQL, SQLite)
- `.objects.all()`, `.filter()`, `.get()` are cleaner than SQL
- **Productivity Boost:** ORM saved time—no need to learn SQL syntax

---

### Prompt 3: Forms & CSRF Protection
**Used for:** Understanding form security

**Prompt:**
```
"What is CSRF and why does Django require {% csrf_token %} 
in every form? How does it protect my app?"
```

**What I Learned:**
- CSRF (Cross-Site Request Forgery) is a common attack
- `{% csrf_token %}` adds a hidden token to validate requests
- Django validates this automatically—I don't need to implement it
- **Security Boost:** Template forms are secure by default

---

### Prompt 4: URL Routing & Named URLs
**Used for:** Understanding URL patterns

**Prompt:**
```
"Why use named URLs in Django (path(..., name='todo_list')) 
instead of hardcoding '/todos/' in templates?"
```

**What I Learned:**
- Named URLs let you refactor routes without breaking templates
- `{% url 'todo_list' %}` dynamically generates the path
- If you change `/todos/` to `/my-todos/`, everything updates automatically
- **Refactoring Benefit:** Makes code more maintainable

---

### Prompt 5: Migrations & Database Versioning
**Used for:** Understanding migrations

**Prompt:**
```
"What are Django migrations? Why not just run raw SQL to create tables?
How do I safely change my database schema in production?"
```

**What I Learned:**
- Migrations track all database changes over time
- `makemigrations` creates migration files (like git commits for DB)
- `migrate` applies them to the database
- Easy rollback if something goes wrong
- **Confidence Boost:** I can safely change my DB schema without losing data

---

## Common Errors & How to Fix Them

### Error 1: Invalid Converter in URL Pattern

**Error Message:**
```
django.core.exceptions.ImproperlyConfigured: 
URL route '<ink:pk>/update/' uses invalid converter 'ink'.
```

**Cause:** Typo in URL pattern—used `<ink:pk>` instead of `<int:pk>`

**Solution:**
```python
# ❌ WRONG
path('<ink:pk>/delete/', views.todo_delete, name='todo_delete')

# ✅ CORRECT
path('<int:pk>/delete/', views.todo_delete, name='todo_delete')
```

**Why it happened:** Django has built-in converters: `int`, `str`, `slug`, `uuid`. `ink` isn't one of them.

---

### Error 2: "TemplateDoesNotExist"

**Error Message:**
```
TemplateDoesNotExist at /todos/
todos/todo_list.html
```

**Cause:** Template file in wrong folder

**Solution:** Verify folder structure:
```
todos/
├── templates/          # ← Must be here
│   └── todos/          # ← App name as subfolder
│       └── todo_list.html
```

---

### Error 3: "Table Does Not Exist"

**Error Message:**
```
django.db.utils.OperationalError: no such table: todos_todo
```

**Cause:** Forgot to run migrations

**Solution:**
```bash
python manage.py migrate
```

---

### Error 4: "ModuleNotFoundError: No module named 'todos'"

**Cause:** App not registered in `INSTALLED_APPS`

**Solution:** Add to `todoproject/settings.py`:
```python
INSTALLED_APPS = [
    # ... other apps
    'todos',  # ← ADD THIS
]
```

---

## Testing Your App

### Manual Testing Checklist

Run the server:
```bash
python manage.py runserver
```

**Test each feature:**

- [ ] Navigate to `http://127.0.0.1:8000/todos/`
- [ ] See "No todos yet" message
- [ ] Click "+ Add New Todo" button
- [ ] Fill in title & description, click "Save"
- [ ] See todo appear in list
- [ ] Click "○ Mark Done" → todo gets strikethrough
- [ ] Click "✓ Done" → strikethrough disappears
- [ ] Click "Delete" → todo removed from list
- [ ] Visit `http://127.0.0.1:8000/admin/` and log in
- [ ] See Todo model in admin
- [ ] Create, edit, delete todos from admin

---

## Project Structure & File Guide

| File | Purpose | What to Edit |
|------|---------|-------------|
| `todos/models.py` | Database schema | Add fields to Todo model |
| `todos/views.py` | Business logic | Add/modify views |
| `todos/urls.py` | URL routing | Add new routes |
| `todos/forms.py` | Form validation | Customize form fields |
| `todos/templates/todos/` | HTML pages | Edit templates |
| `todos/admin.py` | Admin interface | Customize admin |
| `todoproject/settings.py` | Project settings | Configure project-wide |
| `todoproject/urls.py` | Main routes | Include app URLs |

---

## Next Steps: Extending Your Todo App

Once you're comfortable with the basics, extend the app with:

### 1. User Authentication
```
Goal: Each user has their own todos
Learn: Django's built-in User model, login/logout, permissions
```

**Hint for next phase:**
```python
# In models.py
from django.contrib.auth.models import User

class Todo(models.Model):
    title = models.CharField(max_length=200)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # ← Add this
    # ... rest of fields
```

### 2. Build REST API with Django REST Framework
```
Goal: Serve todo data as JSON instead of HTML
Learn: API endpoints, serialization, HTTP methods (GET/POST/PUT/DELETE)
```

**Install:**
```bash
pip install djangorestframework
```

**Benefits:**
- Use same backend for mobile app, web frontend, etc.
- Separate frontend (React/Vue) from backend (Django)

---

## References & Resources

### Official Documentation
- [Django Official Docs](https://docs.djangoproject.com/)
- [Django for Beginners Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)
- [Django Models API Reference](https://docs.djangoproject.com/en/stable/topics/db/models/)

### Helpful Concepts
- [Understanding Django ORM](https://docs.djangoproject.com/en/stable/topics/db/queries/)
- [Template Tags & Filters](https://docs.djangoproject.com/en/stable/ref/templates/builtins/)

---

## Learning Reflection

### What Made This Learning Effective?

1. **Building While Learning** → Concrete project vs abstract concepts
2. **Error-Driven Learning** → Fixing the `<ink:pk>` error taught URL patterns better
3. **MTV Pattern** → Django's structure forced organized code from the start
4. **Admin Panel Magic** → 3 lines of code = full CRUD interface (motivating!)
5. **AI Prompts** → Clarified concepts quickly without getting stuck

### Key Takeaways

✅ Django's "batteries included" means you focus on features, not infrastructure  
✅ Migrations make database changes safe and traceable  
✅ Forms automatic CSRF protection—security by default  
✅ Settings.py controls everything—don't be intimidated  
✅ Admin interface is a massive productivity boost  

---

## How to Use This Guide

**As a Beginner:**
- Follow Steps 1-8 in order
- Test each step before moving forward
- Don't skip migrations!

**As a Reference:**
- Refer to the architecture diagram
- Check file paths when stuck
- Use the Common Errors section

**For Teaching Others:**
- Share this repo
- Pair program through Step 14
- Have them fix the `<ink:pk>` error as a learning exercise

---

## Questions or Issues?

If you hit an error:
1. Check the **Common Errors & How to Fix Them** section
2. Search the error message on Stack Overflow
3. Check [Django documentation](https://docs.djangoproject.com/)

---

**Happy coding!**

Next: Deploy to the web, add more users, or explore Django REST Framework.
