from ultralytics import YOLO
import argparse
import os

def train_food_model(data_yaml, epochs=100, imgsz=640, device='0'):
    """
    Train YOLOv8-seg model for food item detection and segmentation.
    Optimized for 4GB VRAM (Safe-Start configuration).
    """
    # Using 'Small' (yolov8s-seg.pt) instead of Medium for 4GB VRAM compatibility
    model = YOLO('yolov8s-seg.pt')
    
    # Train the model with safe settings for high accuracy (80-90% Target)
    results = model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=imgsz,
        batch=4,          # Safe batch size for 4GB VRAM
        amp=True,         # Enabled Automatic Mixed Precision (saves memory)
        plots=True,
        device=device,
        patience=50,      # Increased patience for higher accuracy
        save=True,
        cache=True,
        workers=4,        # Reduced workers for stability
        # Optimization for High Accuracy:
        cls=1.5,          
        box=0.1,         
        mask=0.15,        
        overlap_mask=True, 
        augment=True,     # Heavy data augmentation enabled
        mosaic=1.0,       
    )
    
    # Export the final model
    model.export(format='onnx')
    print("Training complete! Model saved to 'runs/segment/train/weights/best.pt'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=str, default="data.yaml", help="Path to data.yaml")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--device", type=str, default="0", help="GPU ID (e.g. '0' or 'cpu')")
    args = parser.parse_args()
    
    train_food_model(args.data, args.epochs, device=args.device)
