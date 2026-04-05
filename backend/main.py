import os
import uuid
import shutil
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from .inference import FoodAnalyzer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

analyzer = FoodAnalyzer(model_path='yolov8s-seg.pt')

@app.post("/analyze")
async def analyze_food(file: UploadFile = File(...)):
    temp_dir = "uploads"
    os.makedirs(temp_dir, exist_ok=True)
    temp_filename = f"{uuid.uuid4()}.{file.filename.split('.')[-1]}"
    temp_path = os.path.join(temp_dir, temp_filename)
    
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        results = analyzer.analyze_image(temp_path)
        totals = {
            "weight": sum(r["weight"] for r in results),
            "calories": sum(r["calories"] for r in results),
            "proteins": sum(r["proteins"] for r in results),
            "carbs": sum(r["carbs"] for r in results),
            "fats": sum(r["fats"] for r in results)
        }
        return {"items": results, "totals": totals}
    except Exception as e:
        return {"error": str(e)}
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
