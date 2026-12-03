from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from database import engine
from models import Base
from crud import router as crud_router

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(crud_router, prefix='/todo', tags=["Crud Router"])

@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/todo/")  # /docs me dekh ke sahi path rakhna
