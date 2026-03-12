from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uvicorn

app = FastAPI()

# 1. Hamara Data Model (Project ka structure)
class Project(BaseModel):
    title: str
    description: str
    is_completed: bool = False

# 2. Hamari Temporary Basket (Storage in RAM)
my_projects_list = []

# --- ROUTES ---

# Route 1: Home (Sirf check karne ke liye)
@app.get("/")
def read_root():
    return {"message": "Hello Jayshri! Your FastAPI Project Partner is here."}

# Route 2: View All Projects (Read)
@app.get("/get-all-projects")
def get_all():
    return {"all_projects": my_projects_list, "total": len(my_projects_list)}

# Route 3: Create a New Project (Create)
@app.post("/create-project")
def create_new_project(project: Project):
    my_projects_list.append(project)
    return {
        "status": "Success", 
        "message": f"Project '{project.title}' added!",
        "current_data": project
    }

# Route 4: Delete a Project by Title (Delete)
@app.delete("/delete-project/{project_title}")
def delete_project(project_title: str):
    global my_projects_list
    original_count = len(my_projects_list)
    
    # List filtering: Sirf wo jo delete nahi karne
    my_projects_list = [p for p in my_projects_list if p.title != project_title]
    
    if len(my_projects_list) < original_count:
        return {"message": f"Project '{project_title}' deleted successfully!"}
    
    return {"message": "Project not found!", "error": True}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)