from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine
from app.core.exceptions import register_exception_handlers
from app.core.notifications import initialize_firebase

# Importacion de todos los modelos para que SQLAlchemy registre las tablas correctamente
from app.modules.auth import models as auth_models  # noqa: F401
from app.modules.usuarios import models as usuarios_models  # noqa: F401
from app.modules.categorias import models as categorias_models  # noqa: F401
from app.modules.plantas import models as plantas_models  # noqa: F401
from app.modules.favoritos import models as favoritos_models  # noqa: F401
from app.modules.publicaciones import models as publicaciones_models  # noqa: F401
from app.modules.bitacoras import models as bitacoras_models  # noqa: F401

# Routers de los 7 modulos (28 endpoints en total)
from app.modules.auth.router import router as auth_router
from app.modules.usuarios.router import router as usuarios_router, admin_router as admin_usuarios_router
from app.modules.categorias.router import router as categorias_router
from app.modules.plantas.router import router as plantas_router
from app.modules.favoritos.router import router as favoritos_router
from app.modules.publicaciones.router import router as publicaciones_router
from app.modules.bitacoras.router import router as bitacoras_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Crea las tablas en MySQL si aun no existen
    Base.metadata.create_all(bind=engine)
    initialize_firebase(settings.FCM_CREDENTIALS_PATH)
    yield


app = FastAPI(
    title="API Red Social y Enciclopedia de Plantas",
    description="API REST para aplicación móvil de comunidad de plantas y panel web administrativo.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

API_PREFIX = "/api/v1"
app.include_router(auth_router, prefix=API_PREFIX)
app.include_router(usuarios_router, prefix=API_PREFIX)
app.include_router(plantas_router, prefix=API_PREFIX)
app.include_router(categorias_router, prefix=API_PREFIX)
app.include_router(favoritos_router, prefix=API_PREFIX)
app.include_router(publicaciones_router, prefix=API_PREFIX)
app.include_router(bitacoras_router, prefix=API_PREFIX)
app.include_router(admin_usuarios_router, prefix=API_PREFIX)
