reservas = {1: {"nombre": "Jose", "edad": 21,"personas": 3}, 2: {"nombre": "Mafe","edad": 20, "personas": 2}}

def buscar_reserva(reserva_id: int):
    ''' Function: consult the information of a reservation (in this case nombre and personas) only by knowing the id of it
    reserva_id (int): by knowing the properties of dictinaries, it refers to the key regarding the booking reservation. In this case a value type int'''

    if reserva_id not in reservas: #In this case we use not in only in case the condition doesn't apply
        raise ValueError("No existe esta reserva")  #Trigger the error if the code number does not exist
    return reservas[reserva_id] #Retrieve all the information by calling the id. in this case by calling 1 or 2, we get all the information from the reservation


print(buscar_reserva(1))

print(buscar_reserva(3))