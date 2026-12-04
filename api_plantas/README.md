# API REST - Red Social y Enciclopedia de Plantas (FastAPI + MySQL)

Backend modular construido con **FastAPI**, **SQLAlchemy** y **MySQL**, con 28 endpoints para la aplicación móvil y el panel web de administración.

## Estructura del proyecto

```text
api_plantas/
├── app/
│   ├── core/                # Configuracion, BD MySQL, JWT, dependencias y errores globales
│   ├── modules/
│   │   ├── auth/            # Registro y login (2 endpoints)
│   │   ├── usuarios/        # Perfil, notificaciones y listado admin (4 endpoints)
│   │   ├── categorias/      # CRUD de categorias (4 endpoints)
│   │   ├── plantas/         # Enciclopedia de plantas (5 endpoints)
│   │   ├── favoritos/       # Plantas favoritas del usuario (3 endpoints)
│   │   ├── publicaciones/   # Muro comunitario y comentarios con notificaciones (6 endpoints)
│   │   └── bitacoras/       # Bitacora personal de plantas (4 endpoints)
│   └── main.py              # Punto de entrada FastAPI, CORS y routers (/api/v1)
├── scripts/
│   └── seed_admin.py        # Script para crear el primer usuario Administrador
├── sql/
│   └── schema.sql           # Script DDL en MySQL (opcional si prefieres crear tablas manual)
├── .env.example
├── requirements.txt
└── README.md
```

## Puesta en marcha

1. **Crea la base de datos en MySQL:**
   ```sql
   CREATE DATABASE pochota CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
   *(Opcional: puedes ejecutar `sql/schema.sql`, aunque FastAPI también crea las tablas automáticamente al arrancar).*

   > El esquema coincide con las tablas y columnas del diagrama. `create_all()` crea tablas faltantes, pero no renombra ni modifica tablas existentes: usa una base nueva o prepara una migración respaldada antes de aplicar estos cambios a una base con datos.

2. **Crea el entorno virtual e instala dependencias:**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux / macOS:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Configura tus variables de entorno:**
   Copia `.env.example` a `.env` y ajusta tu usuario/contraseña de MySQL en `DATABASE_URL`.

4. **Crea un administrador inicial (para el panel web):**
   ```bash
   python -m scripts.seed_admin
   ```

5. **Inicia el servidor:**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Documentación interactiva (Swagger UI):**
   Abre en tu navegador: `http://localhost:8000/docs`

## Notas importantes

- **Imágenes:** `foto_publicacion` acepta hasta 3000 caracteres; las demás columnas de imagen siguen limitadas a 500.
- **Bases de datos existentes:** `create_all()` no modifica columnas existentes. Para ampliar `foto_publicacion`, ejecuta `ALTER TABLE Publicacion MODIFY Foto_publicacion VARCHAR(3000) NULL;`.
- **Campos de comunidad y bitácora:** Las publicaciones usan `contenido` y `foto_publicacion`; los comentarios, `comentario`; y las anotaciones, `planta_id` y `anotacion`. La fecha de registro se genera automáticamente.
- **Autenticación:** Los endpoints de registro e inicio de sesión reciben `contrasena` junto con `correo`.
- **Notificaciones:** Al comentar una publicación ajena se registra una notificación ligada al comentario. El esquema no incluye token de dispositivo, así que no se envían notificaciones push.
- **Actualizaciones parciales (`PATCH`):** Los endpoints de edición de perfil, plantas, categorías, publicaciones y bitácora aceptan campos opcionales (mínimo 1 campo requerido).
