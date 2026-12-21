# from fastapi import FastAPI, Request
# from fastapi.responses import HTMLResponse
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates
# from pymongo import MongoClient
# app = FastAPI()
# app.mount("/static", StaticFiles(directory="static"), name="static")
# templates = Jinja2Templates(directory="templates")
#
# conn = MongoClient("mongodb://localhost:27017")
#
# @app.get("/", response_class=HTMLResponse)
# async def read_item(request: Request):
#     docs = conn.Notes.notes.find({}) # conn.{DB Name}.{Cluster Name}.find_one({})
#     newDocs = []
#     for doc in docs:
#         newDocs.append({
#             "id" : doc["_id"],
#             "notes" : doc["notes"]
#         })
#     return templates.TemplateResponse(
#         request=request, name="index1.html", context={"newDocs" : newDocs}
#     )
#
# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: str | None = None):
#     return {"item_id": item_id, "q": q}