from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Demo API")

# Allow Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/hello")
def hello():
    return {
        "success": True,
        "message": "Hello from FastAPI 🚀"
    }

@app.get("/api/users")
def get_users():
    return [
        {"id": 1, "name": "Vishal"},
        {"id": 2, "name": "Deevsh"}
    ]
