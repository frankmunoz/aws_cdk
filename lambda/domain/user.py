# MyPy: tipos de datos en los parámetros y valores de retorno
from typing import Optional, Dict

def get_user(user_id: str, table: any) -> Optional[Dict]:

    print("inside get_user with user_id:", user_id)
    id = int(user_id)
    if id > 0 and id < 10:
        print("Condicionado entre 1 y 10")
        return table.get_item(Key={"id": user_id})
    else:
        print("Debio dar error")
        raise AttributeError("El ID del usuario no es válido")
 