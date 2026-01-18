from database import engine
from models import Job  # IMPORTANTE: fuerza a cargar el modelo
from database import Base

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("✅ Base de datos inicializada")