from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Разрешаем фронтенду обращаться к бэкенду
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # "*" означает "разрешить запросы с ЛЮБЫХ сайтов"
    allow_credentials=True,
    allow_methods=["*"],  # Разрешаем все методы (GET, POST, DELETE и т.д.)
    allow_headers=["*"],  # Разрешаем любые заголовки
)

@app.get("/")
def home():
    return {"message": "API готов к работе с Vercel!"}

@app.get("/anime")
def get_anime():
    return [
        {"id": 1, "title": "Naruto", "score": 8.3},
        {"id": 2, "title": "Attack on Titan", "score": 9.0}
    ]