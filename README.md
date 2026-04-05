# Food Intelligence Analysis System

This system uses YOLOv8-seg to detect multiple food items, estimate their weight using plate-size calibration, and calculate total nutritional values.

## 🚀 Training Instructions (For the GPU Laptop)

Your friend should follow these steps to train the model:

### 1. Download Datasets
You need two primary datasets for this system:

*   **FoodSeg103 (for Segmentation):** [Download Link](https://xiongweiwu.github.io/foodseg103.html)
*   **Nutrition5k (for Weight/Nutrition):** [Download Link](https://github.com/google-research-datasets/Nutrition5k)

### 2. Setup Environment
```bash
pip install -r requirements.txt
```

### 3. Start Training (Safe for 4GB VRAM)
Run the training script to optimize for high accuracy (80-90%):
```bash
python scripts/train_model.py --data data/yolo_food/data.yaml --epochs 100 --device 0
```
*The model will be saved to `runs/segment/train/weights/best.pt`.*

---

## 🛠️ Running the Application

### 1. Backend (FastAPI)
Once training is complete, move the `best.pt` file to the `backend/` directory.
```bash
cd backend
python main.py
```

### 2. Frontend (React/Vite)
```bash
cd frontend
npm install
npm run dev
```

## 🍱 Indian Food Support
I have pre-configured entries for:
- Paneer Tikka, Butter Chicken, Dal Tadka, Roti, Samosa, Biryani, Chana Masala, Dosa.
- To add more, edit `backend/nutrition_db.py`.
