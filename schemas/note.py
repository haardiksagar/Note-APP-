def noteEntity(item) -> dict:
    """this item is also a dict here that's why item["_id"] is
    possible"""
    return{
        "id": str(item["_id"]),
        "title": item["title"],
        "desc": item["desc"],
        "important": item["important"],
    }