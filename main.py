from fastapi import FastAPI

from contextlib import asynccontextmanager

from databases.database import create_db_and_tables, engine

from modules.module import routes, register_exceptions_handlers, generate_seeds


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables(engine)
    generate_seeds()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(routes)

register_exceptions_handlers(app)
