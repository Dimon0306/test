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
    