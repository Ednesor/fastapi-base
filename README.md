# FastAPI Base Project

Base de proyecto para FastAPI con PostgreSQL, SQLModel y Docker Compose. Guía completa para configuración inicial y desarrollo.

## 📋 Requisitos Previos

- **Python 3.10+**
- **Docker y Docker Compose**
- **Git** (opcional, pero recomendado)
- **pip** (generalmente incluido con Python)

## 🚀 Inicio Rápido

### 1. Clonar o descargar el proyecto

```bash
git clone <repository-url>
cd fastapi-base
```

### 2. Configurar el Virtual Environment (venv)

#### **Windows (PowerShell)**

```powershell
# Crear el virtual environment
python -m venv venv

# Activar el virtual environment
# Opción 1: Usar el script de activación directo
.\venv\Scripts\Activate.ps1

# Opción 2: Si tienes problemas de permisos, usar ExecutionPolicy
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

Una vez activado, deberías ver `(venv)` al inicio de tu terminal.

#### **Linux / macOS**

```bash
# Crear el virtual environment
python3 -m venv venv

# Activar el virtual environment
source venv/bin/activate
```

Una vez activado, deberías ver `(venv)` al inicio de tu terminal.

### 3. Instalar Dependencias

Con el venv activado, ejecuta:

```bash
pip install -r requirements.txt
```

**Dependencias principales:**
- `fastapi[standard]` - Framework web moderno
- `uvicorn[standard]` - Servidor ASGI
- `sqlmodel` - ORM moderno (combina SQLAlchemy + Pydantic)
- `psycopg2-binary` - Driver para PostgreSQL
- `pydantic-settings` - Gestión de configuración
- `python-dotenv` - Carga de variables de entorno

### 4. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```bash
cp .env.example .env  # Si existe el archivo .env.example
# O crea uno nuevo con:
```

Edita el archivo `.env` con tus valores:

```env
# Database Configuration
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=fastapi_db
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5433/fastapi_db
```

⚠️ **Importante:** No commits `.env` a Git. Está en `.gitignore`.

### 5. Ejecutar PostgreSQL con Docker Compose

#### **Iniciar la base de datos**

```bash
docker-compose up -d
```

**Esto hará:**
- Descarga la imagen de PostgreSQL 15 (si no la tiene)
- Crea un contenedor con la base de datos
- Expone el puerto 5433 en tu máquina local
- Los datos se persisten en la carpeta `./data`

#### **Verificar que la BD está corriendo**

```bash
docker-compose ps
```

Deberías ver algo como:
```
NAME      COMMAND                  SERVICE   STATUS       PORTS
db        "docker-entrypoint..."   db        Up (healthy) 0.0.0.0:5433->5432/tcp
```

#### **Ver logs de la BD**

```bash
docker-compose logs -f db
```

#### **Detener la base de datos**

```bash
docker-compose down
```

⚠️ Los datos se mantienen en la carpeta `./data`. Para eliminar completamente:
```bash
docker-compose down -v
```

### 6. Ejecutar la Aplicación FastAPI

Con el venv activado y Docker Compose corriendo:

```bash
uvicorn main:app --reload
```

**Opciones útiles:**
- `--reload` - Reinicia el servidor al detectar cambios (desarrollo)
- `--host 0.0.0.0` - Accesible desde la red (default: localhost)
- `--port 8000` - Puerto personalizado (default: 8000)

**Acceder a la API:**
- API: http://localhost:8000
- Docs (Swagger): http://localhost:8000/docs
- Docs alternativa (ReDoc): http://localhost:8000/redoc

## 📁 Estructura del Proyecto

```
fastapi-base/
├── main.py                    # Punto de entrada de FastAPI
├── requirements.txt           # Dependencias del proyecto
├── docker-compose.yml         # Configuración de servicios
├── .env                       # Variables de entorno (NO commitar)
├── .env.example               # Ejemplo de .env (commitar)
├── .gitignore                 # Archivos a ignorar en Git
├── README.md                  # Este archivo
├── venv/                      # Virtual environment (NO commitar)
├── data/                      # Volumen de PostgreSQL (generado por Docker)
│
├── app/
│   ├── __init__.py
│   ├── core/
│   │   ├── config.py          # Configuración (pydantic-settings)
│   │   └── database.py        # Conexión a BD
│   │
│   └── modules/
│       └── example/
│           ├── __init__.py
│           ├── models.py      # Modelos SQLModel
│           ├── schemas.py     # Esquemas Pydantic (requests/responses)
│           ├── crud.py        # Operaciones de BD (Create, Read, Update, Delete)
│           └── router.py      # Rutas/Endpoints
│
└── tests/                     # Tests (opcional)
    ├── __init__.py
    └── test_example.py
```

## 🔧 Flujo de Desarrollo Típico

1. **Activar el venv:**
   ```bash
   # Windows
   .\venv\Scripts\Activate.ps1
   
   # Linux
   source venv/bin/activate
   ```

2. **Asegurar que PostgreSQL está corriendo:**
   ```bash
   docker-compose up -d
   ```

3. **Ejecutar el servidor:**
   ```bash
   uvicorn main:app --reload
   ```

4. **Desarrollar:**
   - Edita los modelos en `app/modules/example/models.py`
   - Crea rutas en `app/modules/example/router.py`
   - El servidor se recargará automáticamente

5. **Crear nuevas migraciones/esquemas:**
   - Los modelos SQLModel crean las tablas automáticamente en el lifespan de FastAPI

## 🧪 Testing

Ejecutar tests con pytest:

```bash
pytest
```

Con cobertura:

```bash
pytest --cov=app
```

Watch mode (reinicia al cambiar archivos):

```bash
pytest-watch
```

## 📝 Linting y Formateo

### **Black** (Formatear código)

```bash
black app/
```

### **Ruff** (Linting)

```bash
ruff check app/
ruff check app/ --fix  # Arreglar automáticamente
```

## 🐛 Troubleshooting

### Error: "No module named 'app'"

**Solución:** Asegúrate de que:
1. El venv está activado
2. Ejecutas desde la raíz del proyecto
3. Ejecutas: `pip install -r requirements.txt`

### Error: "postgresql connection refused"

**Solución:**
1. Verifica que Docker está corriendo: `docker ps`
2. Inicia la BD: `docker-compose up -d`
3. Verifica la URL en `.env`: debe ser `postgresql+psycopg2://postgres:postgres@localhost:5433/fastapi_db`
4. Espera a que PostgreSQL esté listo (puede tomar unos segundos)

### Error: "ExecutionPolicy" en PowerShell

**Solución:**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### Los datos de PostgreSQL no persisten

**Solución:** Los datos están en la carpeta `./data`. Si la eliminas, se pierden. Para preservarlos:
```bash
docker-compose down  # NO uses -v
```

## 📚 Recursos Útiles

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SQLModel Docs](https://sqlmodel.tiangolo.com/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Docker Compose Docs](https://docs.docker.com/compose/)
- [Pydantic Docs](https://docs.pydantic.dev/)

## 💡 Comandos Rápidos de Referencia

```bash
# venv
python -m venv venv                           # Crear
.\venv\Scripts\Activate.ps1                   # Activar (Windows PS)
source venv/bin/activate                      # Activar (Linux)
deactivate                                    # Desactivar

# Dependencias
pip install -r requirements.txt               # Instalar
pip freeze > requirements.txt                 # Actualizar archivo

# Docker
docker-compose up -d                          # Iniciar servicios
docker-compose down                           # Detener
docker-compose logs -f                        # Ver logs
docker-compose ps                             # Estado

# FastAPI
uvicorn main:app --reload                     # Dev
uvicorn main:app --host 0.0.0.0 --port 8000 # Production-like

# Testing
pytest                                        # Ejecutar tests
pytest -v                                     # Verbose
pytest --cov=app                              # Con cobertura

# Formateo
black app/                                    # Formatear
ruff check app/ --fix                         # Linting + Fix
```

## 📝 Checklist para Nuevos Proyectos

- [ ] Clonar/descargar repositorio
- [ ] Crear `.env` con variables de entorno
- [ ] Crear venv: `python -m venv venv`
- [ ] Activar venv
- [ ] Instalar dependencias: `pip install -r requirements.txt`
- [ ] Iniciar PostgreSQL: `docker-compose up -d`
- [ ] Ejecutar servidor: `uvicorn main:app --reload`
- [ ] Acceder a http://localhost:8000/docs
- [ ] Empezar a desarrollar

---

**Última actualización:** 2026-04-18  
**Versión:** 1.0
