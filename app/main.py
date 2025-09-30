from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app import routes, models
from app.database import engine

models.Base.metadata.create_all(bind= engine)

app = FastAPI(title="Carbon Footprint Tracker")

app.mount("/static", StaticFiles(directory= "static"), name= "static")

templates = Jinja2Templates(directory= "templates")

app.include_router(routes.router)