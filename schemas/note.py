def noteEntity(item) -> dict: #item comes from the DB
    # This function converts a raw MongoDB document(which is a dict) into a clean, JSON-ready dict for the response.
    """this item is also a dict here that's why item["_id"] is
    possible"""
    return{
        "id": str(item["_id"]),
        "title": item["title"],
        "desc": item["desc"],
        "important": item["important"],
    }

def notesEntity(items) -> list:
    return [noteEntity(item) for item in items] # line is same as below code just a short form
# result = []
# for item in items:
#     result.append(noteEntity(item))
# return result
