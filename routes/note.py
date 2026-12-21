import fastapi
from fastapi import APIRouter
from models.note import Note
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from config.db import conn
from fastapi.templating import Jinja2Templates
from schemas.note import noteEntity, notesEntity

note = APIRouter() #It is like used to make the API of note.py in routes work in the index.py
templates = Jinja2Templates(directory="templates")
@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = conn.Notes.notes.find({}) # conn.{DB Name}.{Cluster Name}.find_one({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id": str(doc["_id"]),
            "title": doc.get("title", ""),
            "desc": doc.get("desc", ""),
            "important": doc.get("important", False),
        })
    return templates.TemplateResponse(
        request=request, name="index1.html", context={"newDocs" : newDocs}
    )

@note.post("/")
async def create_note(request: Request):
    # inserted_note = conn.notes.notes.insert_one(dict(note))# stored in the DB
    # return noteEntity(inserted_note) # after storing sent back to the client to see what they stored
    form = await request.form()
    note = conn.Notes.notes.insert_one(dict(form))
    return {"Success" : True}