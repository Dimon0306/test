from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI(title="Hair Client Service", description="Простой сервис для управления клиентами")

class ClientCreate(BaseModel):
    name: str
    phone: str
    hair_type: str |None = None
    
class ClienResponse(BaseModel):
    id :str
    name: str
    phone: str
    hair_type: str | None = None
    
clients_db = {}

@app.get('/')
def root():
    return{"greeting":"Hello World"}

@app.post("/client/", response_model=ClienResponse)
def create_client(client:ClientCreate) -> dict:
    
    
    client_id = str(uuid.uuid4())
    
    new_client_data = {
        "id": client_id,
        "name": client.name,
        "phone": client.phone,
        "hair_type": client.hair_type
        }
    clients_db[client_id] = new_client_data
    return new_client_data

@app.get("/clients/", response_model=list[ClienResponse])
def get_clients():
    return list(clients_db.values())


@app.delete("/client/{client_id}", response_model=dict)
def delete_client(client_id: str):
    # Проверяем, есть ли такой клиент в базе
    if client_id not in clients_db:
        # Если нет, возвращаем ошибку 404 (Not Found)
        raise HTTPException(status_code=404, detail=f"Client with id {client_id} not found")
    
    # Удаляем клиента из словаря
    deleted_client = clients_db.pop(client_id)
    
    return {"message": f"Client {deleted_client['name']} successfully deleted"}


        
@app.get("/clients/search")
def search_client_by_phone(phone: str):
    # Ищем клиента по телефону
    for client in clients_db.values():
        if client["phone"] == phone:
            return client
    raise HTTPException(status_code=404, detail="Client not found")