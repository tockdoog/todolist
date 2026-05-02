# 🚀 FastAPI ToDo API

REST API para gestión de tareas desarrollada con FastAPI, SQLModel y SQLite, con una interfaz web básica en HTML, CSS y JavaScript.

Este proyecto fue desarrollado como práctica de backend para aplicar conceptos de:

- Arquitectura modular
- CRUD completo
- Validaciones con Pydantic
- Middleware
- Testing
- Integración frontend + backend

---

# 📸 Preview

> *(Agrega aquí una captura cuando tengas la UI terminada)*

```md
![preview](assets/preview.png)
```

---

# ✨ Features

✅ Crear tareas  
✅ Listar tareas  
✅ Obtener tarea por ID  
✅ Actualizar tareas (PUT)  
✅ Actualización parcial (PATCH)  
✅ Eliminar tareas  
✅ Filtrar tareas por prioridad  
✅ Middleware para medir tiempo de respuesta  
✅ Validaciones con Pydantic  
✅ Testing con Pytest  
✅ Interfaz visual conectada a la API  

---

# 🛠️ Tech Stack

Backend:

- :contentReference[oaicite:0]{index=0}
- :contentReference[oaicite:1]{index=1}
- :contentReference[oaicite:2]{index=2}
- Python 3.11

Frontend:

- HTML5
- CSS3
- JavaScript (Fetch API)

Testing:

- :contentReference[oaicite:3]{index=3}

Version Control:

- :contentReference[oaicite:4]{index=4}
- :contentReference[oaicite:5]{index=5}

---

# 📂 Project Structure

```bash
todolist/
│
├── app/
│   ├── database/
│   ├── middlewares/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── static/
│   └── main.py
│
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone repository

```bash
git clone https://github.com/TU-USUARIO/fastapi-todo-api.git
```

## 2. Enter project

```bash
cd fastapi-todo-api
```

## 3. Create virtual environment

```bash
python -m venv venv
```

## 4. Activate environment

Windows:

```bash
venv\Scripts\activate
```

Git Bash:

```bash
source venv/Scripts/activate
```

## 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run project

```bash
uvicorn app.main:app --reload
```

Application:

```bash
http://127.0.0.1:8000
```

Swagger documentation:

```bash
http://127.0.0.1:8000/docs
```

---

# 🧪 Run tests

```bash
pytest
```

---

# 📌 Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get task by ID |
| GET | `/tasks/priority/{priority}` | Filter by priority |
| POST | `/tasks` | Create task |
| PUT | `/tasks/{id}` | Update task |
| PATCH | `/tasks/{id}` | Partial update |
| DELETE | `/tasks/{id}` | Delete task |

---

# 📚 Concepts Applied

En este proyecto se aplicaron conceptos de:

- REST API Design
- Dependency Injection
- Schema Validation
- Middleware
- ORM
- Unit Testing
- Modular Architecture
- HTTP Methods
- Error Handling

---

# 👨‍💻 Author

**Jorge Andrei Hernández**

Software Engineering Student | Backend Developer in progress

GitHub:

> https://github.com/TU-USUARIO

LinkedIn:

> *(Agrega tu LinkedIn aquí si lo tienes)*

---

# 🎯 Next Improvements

- [ ] Authentication with JWT
- [ ] Docker support
- [ ] Pagination
- [ ] Search by title
- [ ] Deployment to cloud
- [ ] CI/CD
