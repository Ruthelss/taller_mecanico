from fastapi import FastAPI
from database import engine, Base

import models.cliente
import models.vehiculo
import models.orden_servicio

from controllers.cliente import router as router_clientes
from controllers.vehiculo import router as router_vehiculos
from controllers.orden_servicio import router as router_ordenes

# Crea las tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Taller Mecánico - CRUD Completo")

app.include_router(router_clientes)
app.include_router(router_vehiculos)
app.include_router(router_ordenes)