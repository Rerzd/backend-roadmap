from fastapi import FastAPI
from fastapi import HTTPException

reservas = {1: {"nombre": "Jose", "edad": 21, "personas": 4}, 2: {"nombre": "Mafe", "edad": 20,  "personas": 2 }}
app = FastAPI()

@app.get("/reserva/{reserva_id}")
def reservar(reserva_id: int):
    if reserva_id not in reservas:
        raise HTTPException(status_code = 404, detail = "No encontrado")
    return reservas[reserva_id]