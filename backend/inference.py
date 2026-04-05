import cv2
import numpy as np
from ultralytics import YOLO
from .nutrition_db import NUTRITION_DATA, STANDARD_PLATE_DIAMETER

class FoodAnalyzer:
    def __init__(self, model_path='yolov8s-seg.pt'):
        # Load the trained model
        self.model = YOLO(model_path)
        
    def analyze_image(self, image_path):
        results = self.model(image_path)[0]
        
        # 1. Find the Plate to establish scale
        plate_pixel_diameter = None
        for i, box in enumerate(results.boxes):
            class_id = int(box.cls[0])
            label = results.names[class_id]
            
            if label.lower() == "plate":
                x1, y1, x2, y2 = box.xyxy[0]
                plate_pixel_diameter = max(x2 - x1, y2 - y1)
                break
        
        if not plate_pixel_diameter:
            pixels_per_cm = 20 # Fallback
        else:
            pixels_per_cm = float(plate_pixel_diameter / STANDARD_PLATE_DIAMETER)
            
        final_results = []
        for i, (box, mask) in enumerate(zip(results.boxes, results.masks)):
            class_id = int(box.cls[0])
            label = results.names[class_id]
            
            if label.lower() == "plate":
                continue
                
            mask_data = mask.data[0].cpu().numpy()
            pixel_area = np.sum(mask_data > 0)
            area_cm2 = pixel_area / (pixels_per_cm ** 2)
            
            food_info = NUTRITION_DATA.get(label.lower(), {"calories": 100, "proteins": 5, "carbs": 10, "fats": 2, "density": 1.0, "thickness": 2.0})
            
            volume_cm3 = area_cm2 * food_info['thickness']
            weight_g = volume_cm3 * food_info['density']
            nutrition_scale = weight_g / 100.0
            
            item_report = {
                "label": label,
                "weight": round(weight_g, 1),
                "calories": round(food_info['calories'] * nutrition_scale, 1),
                "proteins": round(food_info['proteins'] * nutrition_scale, 1),
                "carbs": round(food_info['carbs'] * nutrition_scale, 1),
                "fats": round(food_info['fats'] * nutrition_scale, 1),
                "mask": mask.xy[0].tolist()
            }
            final_results.append(item_report)
            
        return final_results
