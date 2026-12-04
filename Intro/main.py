from fastapi import FastAPI
from fastapi import HTTPException

'''First example:  In this case we use the GET method in order to consult if the id_reserva is in the dict "reservas" '''

reservas = {1: {"nombre": "Jose", "edad": 21, "personas": 4}, 2: {"nombre": "Mafe", "edad": 20,  "personas": 2 }}
app = FastAPI()

@app.get("/reserva/{reserva_id}")
def reservar(reserva_id: int):
    if reserva_id not in reservas:
        raise HTTPException(status_code = 404, detail = "No encontrado")
    return reservas[reserva_id]

'''2. Second example: in this case we are going to delete and existing id_reserva as well as deleting one that does not exist inside the code'''

@app.delete("/reserva/{reserva_id}", status_code = 204)
def borrar(reserva_id : int):
    if reserva_id not in reservas:
        raise HTTPException(status_code= 404, detail = "Error: No existe esta reserva")
    del reservas[reserva_id]

