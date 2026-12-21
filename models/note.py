from pydantic import BaseModel
#pydantic is just used to make sure that the entered data is of this
#specific data type
class Note(BaseModel):
    title: str
    desc: str
    important: bool = None