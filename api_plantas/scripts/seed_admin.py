"""
Crea el primer usuario administrador en la tabla `login` para acceder al panel web.
Uso:
    python -m scripts.seed_admin
"""
from app.core.database import Base, engine, SessionLocal
from app.core.security import hash_password
from app.modules.auth.models import Login

# Asegura que todos los modelos esten registrados
from app.modules.usuarios import models as _u  # noqa: F401
from app.modules.categorias import models as _c  # noqa: F401
from app.modules.plantas import models as _p  # noqa: F401
from app.modules.favoritos import models as _f  # noqa: F401
from app.modules.publicaciones import models as _pub  # noqa: F401
from app.modules.bitacoras import models as _b  # noqa: F401


def seed_admin():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        correo = input("Correo del administrador [admin@plantas.com]: ").strip() or "admin@plantas.com"
        nombre = input("Nombre del administrador [Administrador]: ").strip() or "Administrador"
        password = input("Contraseña [Admin1234!]: ").strip() or "Admin1234!"

        existente = db.query(Login).filter(Login.correo == correo.lower()).first()
        if existente:
            print(f"Ya existe una cuenta con el correo '{correo}'.")
            return

        admin = Login(
            correo=correo.lower(),
            nombre=nombre,
            password=hash_password(password),
            rol="admin",
        )
        db.add(admin)
        db.commit()
        print(f"Administrador '{correo}' creado correctamente.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_admin()
