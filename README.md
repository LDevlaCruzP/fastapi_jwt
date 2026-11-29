# fastapi_jwt

Proyecto de práctica de **Python + FastAPI**. Es un **monolito v1** construido con Clean Architecture y principios SOLID, preparado para evolucionar a microservicios en la v2.

> **Estado actual: Fase 1 de 5** — base arquitectónica, configuración por variables de entorno, health check y documentación OpenAPI.

## Qué incluye la Fase 1

- `src/main.py`: *app factory* `create_app()`, lifespan, CORS y manejo centralizado de errores.
- `src/shared/config.py`: `Settings` con **pydantic-settings**; lee `.env` una sola vez (`@lru_cache`).
- `src/shared/database.py`: engine asíncrono de SQLAlchemy y factoría de sesiones.
- `src/shared/exceptions.py`: errores de dominio con `status_code` y `code`.
- `src/presentation/`: router de `/health`, esquemas Pydantic y composición de dependencias (`deps.py`).
- `src/infrastructure/db/base.py`: `DeclarativeBase` (todavía sin modelos).
- `Dockerfile` + `docker-compose.yml`: API + PostgreSQL 16.

El código no lee `os.environ` directamente: recibe un objeto `Settings` ya construido. Eso permite que el mismo código corra en local, en un PaaS o en AWS cambiando solo el origen de las variables.

## Estructura

```
fastapi_jwt/
├── src/
│   ├── main.py                  # composición raíz (app factory)
│   ├── shared/                  # configuración, BD, errores
│   ├── infrastructure/db/       # base de SQLAlchemy
│   └── presentation/            # rutas, esquemas, dependencias
├── .env.example                 # plantilla versionada
├── .env                         # valores locales (IGNORADO por git)
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

`.env` está en `.gitignore` y `.env.example` se versiona: los secretos nunca entran al repositorio.

## Cómo correrlo

### Sin Docker

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn src.main:app --reload
```

### Con Docker (API + PostgreSQL)

```bash
docker compose up --build
```

El contenedor de la API sobrescribe `DATABASE_URL` con el host `db` (nombre del servicio de Compose). Es el mismo mecanismo que se usa después en Render/Railway o AWS: la plataforma inyecta la variable y el código no cambia.

## Endpoints disponibles

| Recurso | Descripción |
|---|---|
| `GET /api/v1/health` | Health check (`status` + `environment`) |
| `/docs` | Swagger UI generado desde las anotaciones de FastAPI |
| `/redoc` | Documentación alternativa ReDoc |
| `/openapi.json` | Especificación OpenAPI |

## Variables de entorno

| Variable | Uso |
|---|---|
| `ENVIRONMENT` | `local`, `test`, `staging` o `production` |
| `DEBUG` | Modo debug |
| `DATABASE_URL` | Cadena de conexión (asyncpg en local/docker) |
| `SECRET_KEY` | Se usará para JWT en la Fase 2 |
| `ALGORITHM` | Algoritmo de firma JWT |
| `CORS_ORIGINS` | Orígenes permitidos (lista JSON) |

Local: `.env` + pydantic-settings. En cloud: variables del panel de la plataforma o un servicio de secretos (AWS Secrets Manager / SSM). El código de `Settings` es idéntico en ambos casos.

## Roadmap

1. **Fase 1 (actual)**: base, entornos, health y OpenAPI.
2. **Fase 2**: dominio de usuarios, hash Argon2, JWT access/refresh, login y `/me`.
3. **Fase 3**: CRUD de tareas con repositorios y migraciones Alembic.
4. **Fase 4**: tests unitarios e integración.
5. **Fase 5**: README completo, documento de despliegue cloud (Render/Railway → AWS) y roadmap de microservicios v2.
