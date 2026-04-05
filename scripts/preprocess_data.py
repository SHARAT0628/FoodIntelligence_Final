import os
import cv2
import numpy as np
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import shutil
import random

def mask_to_polygons(mask):
    """Convert a binary mask to YOLO polygon format."""
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    polygons = []
    for contour in contours:
        if len(contour) < 3:
            continue
        # Normalize coordinates
        h, w = mask.shape
        polygon = contour.flatten().tolist()
        normalized_polygon = []
        for i in range(0, len(polygon), 2):
            normalized_polygon.append(polygon[i] / w)
            normalized_polygon.append(polygon[i+1] / h)
        polygons.append(normalized_polygon)
    return polygons

def balance_dataset(image_list, labels_dict, factor=2.0):
    """
    Oversample minority classes to balance the dataset.
    labels_dict: {image_name: [class_id1, class_id2, ...]}
    """
    class_counts = {}
    for classes in labels_dict.values():
        for cls in classes:
            class_counts[cls] = class_counts.get(cls, 0) + 1
            
    avg_count = sum(class_counts.values()) / len(class_counts)
    balanced_list = image_list.copy()
    
    for img in image_list:
        classes = labels_dict.get(img, [])
        # If image contains a very rare class, duplicate it
        for cls in classes:
            if class_counts[cls] < avg_count / factor:
                balanced_list.extend([img] * 2) # Simple oversampling
                break
                
    random.shuffle(balanced_list)
    return balanced_list

def prepare_yolo_dataset(raw_data_path, output_path):
    """
    Main function to prepare the dataset.
    raw_data_path: Path to FoodSeg103 or similar
    output_path: Path to save YOLO formatted data
    """
    os.makedirs(f"{output_path}/images/train", exist_ok=True)
    os.makedirs(f"{output_path}/images/val", exist_ok=True)
    os.makedirs(f"{output_path}/labels/train", exist_ok=True)
    os.makedirs(f"{output_path}/labels/val", exist_ok=True)
    
    # Placeholder for actual file iteration logic
    print("Pre-processing dataset...")
    
if __name__ == "__main__":
    pass
