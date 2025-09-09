from fastapi import FastAPI, APIRouter, HTTPException
from configuration import collection
from database.schemas import all_tasks
from database.models import Todo
from bson.objectid import ObjectId
from datetime import datetime

app = FastAPI()
router = APIRouter()

@router.get("/")
async def get_all_todo():
    try:
        data = collection.find({"is_deleted":False})
        return all_tasks(data)
    except Exception as e:
        print("🔥 Error in GET /:", e)   # debug log
        raise HTTPException(status_code=500, detail=f"Error fetching todos: {str(e)}")


@router.post("/")
async def create_task(new_task: Todo):
    try:
        resp = collection.insert_one(dict(new_task))
        return {"status_code": 200, "id": str(resp.inserted_id)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating todo: {e}")

@router.put("/{task_id}")
async def update_task(task_id:str, updated_task:Todo):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            return HTTPException(status_code=404, detail=f"Task does not exist")
        updated_task.updated_at = datetime.timestamp(datetime.now())
        resp = collection.update_one({"_id":id},{"$set":dict(updated_task)})
        return{"status_code":200,"message":"Task updated successfully"} 

    except Exception as e:
        return HTTPException(status_code=404, detail=f"Some error occured{e}")
                                                                                                              
@router.delete("/{task_id}")
async def delete_task(task_id:str):
    try:
        id = ObjectId(task_id)
        existing_doc = collection.find_one({"_id":id,"is_deleted":False})
        if not existing_doc:
            return HTTPException(status_code=404, detail=f"Task does not exist")
        resp = collection.update_one({"_id":id},{"$set":{"is_deleted":True}})
        return{"status_code":200,"message":"Task deleted successfully"} 

    except Exception as e:
        return HTTPException(status_code=404, detail=f"Some error occured{e}")                                                                                                            
                                                                                                                                                                                                                        
app.include_router(router)


