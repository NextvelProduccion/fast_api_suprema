# main.py
from fastapi import FastAPI
from app.routes.user import user
from app.routes.productos import producto
from app.routes.pedidos import pedido
from fastapi.middleware.cors import CORSMiddleware
import os
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de La Suprema"}

app.include_router(user)
app.include_router(producto)
app.include_router(pedido)

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="", port=port)