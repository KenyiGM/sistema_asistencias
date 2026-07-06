# 🕐 Sistema de Asistencias

API REST para la gestión de asistencias de colaboradores en una empresa. Desarrollada con **FastAPI** y **SQLModel**, aplica una arquitectura modular por capas con autenticación JWT y control de acceso por roles.

---

## 🛠 Tecnologías

| Tecnología | Uso |
|---|---|
| **Python 3.14** | Lenguaje principal |
| **FastAPI** | Framework web (REST API) |
| **SQLModel** | ORM (SQLAlchemy + Pydantic) |
| **SQLite** | Base de datos |
| **JWT (python-jose)** | Autenticación stateless |
| **pwdlib** | Hash de contraseñas |
| **pytest** | Pruebas unitarias |
| **uv** | Gestión de entorno y dependencias |

---

## 📂 Estructura del Proyecto

```
sistema_asistencias/
├── core/               # Configuración base, middlewares, dependencias
├── databases/          # Configuración de la base de datos
├── modules/
│   ├── asistencia/     # Lógica de asistencias, marcaciones y tardanzas
│   ├── core/           # Colaboradores, ubicaciones, géneros, estados civiles
│   ├── horario/        # Horarios, detalles y asignaciones
│   ├── organizacion/   # Empresas, sedes, áreas y cargos
│   └── seguridad/      # Usuarios, roles y autenticación
├── tests/              # Suite de pruebas unitarias
├── main.py             # Punto de entrada de la aplicación
└── pyproject.toml
```

Cada módulo sigue una arquitectura en capas:
```
módulo/
├── models/        # Modelos SQLModel (tablas)
├── schemas/       # Schemas Pydantic (request/response)
├── repositories/  # Acceso a base de datos
├── services/      # Lógica de negocio
├── routes/        # Endpoints FastAPI
├── errors/        # Excepciones personalizadas
└── seeds/         # Datos iniciales
```

---

## 🚀 Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/KenyiGM/sistema-asistencias.git
cd sistema-asistencias
```

### 2. Crear y activar entorno virtual
```bash
# Con uv (recomendado)
uv venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate # Linux/macOS

# Con pip
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configurar variables de entorno
```bash
cp .env.example .env
```
Edita el archivo `.env` con tus valores:
```env
SECRET_KEY = "tu_clave_secreta_muy_segura"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
```

### 4. Iniciar la aplicación
```bash
fastapi dev main.py
```

Al iniciar, la aplicación creará automáticamente la base de datos y ejecutará los seeds con los datos iniciales.

---

## 👤 Credenciales de Prueba (Entorno de Desarrollo)

Al iniciar por primera vez, se generan datos de prueba listos para usar:

| Campo | Valor |
|---|---|
| **Usuario** | `admin` |
| **Contraseña** | `admin123` |
| **Rol** | Administrador |

> ⚠️ Estas credenciales son solo para desarrollo local. Cámbialas antes de un despliegue en producción.

---

## 🔐 Autenticación

La API usa **JWT Bearer Token**. Para autenticarte:

1. Realiza un `POST /auth/login` con tu usuario y contraseña.
2. Copia el `access_token` de la respuesta.
3. Agrega el header `Authorization: Bearer <token>` en cada petición.

---

## 👥 Roles y Permisos

| Rol | Descripción |
|---|---|
| `ADMINISTRADOR` | Control completo del sistema |
| `SUPERVISOR` | Gestión de asistencias de colaboradores |
| `COLABORADOR` | Acceso a sus propios datos |

---

## 📋 Módulos y Endpoints Principales

### 🔒 Autenticación (`/auth`)
| Método | Ruta | Descripción |
|---|---|---|
| `POST` | `/auth/login` | Iniciar sesión |

### 👤 Usuarios (`/usuarios`)
| Método | Ruta | Descripción | Rol |
|---|---|---|---|
| `GET` | `/usuarios/` | Listar usuarios | Admin |
| `POST` | `/usuarios/` | Crear usuario | Admin |
| `PUT` | `/usuarios/{id}` | Actualizar usuario | Admin |
| `PATCH` | `/usuarios/{id}/status` | Activar/desactivar | Admin |

### 🕐 Asistencias (`/asistencias`)
| Método | Ruta | Descripción | Rol |
|---|---|---|---|
| `POST` | `/asistencias/hoy` | Generar asistencia del día | Todos |
| `POST` | `/asistencias/marcar/asistencia` | Marcar entrada/salida | Todos |
| `POST` | `/asistencias/marcar/falta` | Registrar falta | Admin/Supervisor |
| `GET` | `/asistencias/` | Listar asistencias | Admin/Supervisor |
| `PUT` | `/asistencias/{id}` | Actualizar asistencia | Admin/Supervisor |

### 📅 Horarios (`/horarios`, `/horarios-detalle`, `/asignaciones`)
- Gestión de horarios laborales con detalle por día de semana.
- Asignación de horarios a colaboradores.

### 🏢 Organización (`/empresas`, `/sedes`, `/areas`, `/cargos`)
- Estructura jerárquica: Empresa → Sede → Área → Cargo.

### 👥 Core (`/colaboradores`, `/paises`, `/departamentos`, `/ciudades`, etc.)
- Información personal de colaboradores.
- Catálogos de ubicaciones geográficas, géneros y estados civiles.

> 📖 Documentación interactiva completa disponible en `http://localhost:8000/docs` (Swagger UI)

---

## 🧪 Pruebas

```bash
pytest
```

La suite cubre los principales flujos de creación de entidades en todos los módulos.

```text
======================== 21 passed in 2.93s ========================
```

---

## 📄 Licencia

Proyecto de uso personal y educativo. Libre para usar como referencia.
