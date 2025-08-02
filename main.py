import uvicorn
from fastapi import FastAPI
from pydantic_settings import BaseSettings
from resources import EntryManager, Entry
from fastapi.middleware.cors import CORSMiddleware

class Settings(BaseSettings):
    DATA_FOLDER: str = '/tmp/'

settings = Settings()
app = FastAPI(title='Todo Backend',
              description='Бэк списка дел')

# origins = [
#     "http://localhost:8000", # адрес на котором запускаете бэк-энд
#     "https://wexler.io"
# ]

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,    # Список разрешенных доменов
    allow_credentials=True,   # Разрешить Cookies и Headers
    allow_methods=["*"],      # Разрешить все HTTP методы
    allow_headers=["*"],      # Разрешить все хедеры
)

@app.get("/")
async def hello_world():
    return {"Hello": "World"}

@app.get("/api/entries/")
async def get_entries():
    manager = EntryManager(settings.DATA_FOLDER)
    manager.load()
    return [entry.json() for entry in manager.entries]

@app.get("/api/get_data_folder/")
async def get_data_folder():
    return {'folder': settings.DATA_FOLDER}

@app.post("/api/save_entries/")
async def save_entries(data: list[dict]):
    manager = EntryManager(settings.DATA_FOLDER)
    manager.entries = [Entry.from_json(item) for item in data]
    manager.save()
    return {'status': 'success'}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)