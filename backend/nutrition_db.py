# Nutrition and Density Database
# Values are estimates per 100g and general density/thickness per food type

NUTRITION_DATA = {
    "apple": {"calories": 52, "proteins": 0.3, "carbs": 14, "fats": 0.2, "density": 0.8, "thickness": 5.0},
    "banana": {"calories": 89, "proteins": 1.1, "carbs": 23, "fats": 0.3, "density": 0.9, "thickness": 3.0},
    "broccoli": {"calories": 34, "proteins": 2.8, "carbs": 7, "fats": 0.4, "density": 0.4, "thickness": 4.0},
    "chicken_breast": {"calories": 165, "proteins": 31, "carbs": 0, "fats": 3.6, "density": 1.05, "thickness": 2.5},
    "cooked_rice": {"calories": 130, "proteins": 2.7, "carbs": 28, "fats": 0.3, "density": 0.7, "thickness": 1.5},
    "bread": {"calories": 265, "proteins": 9, "carbs": 49, "fats": 3.2, "density": 0.25, "thickness": 1.2},
    "egg": {"calories": 155, "proteins": 13, "carbs": 1.1, "fats": 11, "density": 1.03, "thickness": 4.5},
    "pizza": {"calories": 266, "proteins": 11, "carbs": 33, "fats": 10, "density": 0.6, "thickness": 1.5},
    "salad": {"calories": 15, "proteins": 1.4, "carbs": 2.9, "fats": 0.2, "density": 0.2, "thickness": 5.0},
    "steak": {"calories": 271, "proteins": 25, "carbs": 0, "fats": 19, "density": 1.07, "thickness": 2.0},
    # Indian Food Items
    "paneer_tikka": {"calories": 265, "proteins": 18, "carbs": 6, "fats": 19, "density": 1.1, "thickness": 2.5},
    "butter_chicken": {"calories": 250, "proteins": 16, "carbs": 8, "fats": 18, "density": 1.1, "thickness": 4.0},
    "dal_tadka": {"calories": 120, "proteins": 6, "carbs": 18, "fats": 4, "density": 1.05, "thickness": 3.5},
    "roti_naan": {"calories": 260, "proteins": 9, "carbs": 50, "fats": 3.5, "density": 0.4, "thickness": 0.5},
    "samosa": {"calories": 260, "proteins": 4, "carbs": 24, "fats": 17, "density": 0.6, "thickness": 5.0},
    "biryani": {"calories": 200, "proteins": 9, "carbs": 28, "fats": 6, "density": 0.7, "thickness": 3.0},
    "chana_masala": {"calories": 160, "proteins": 7, "carbs": 24, "fats": 4, "density": 1.05, "thickness": 3.5},
    "dosa": {"calories": 160, "proteins": 4, "carbs": 29, "fats": 4, "density": 0.5, "thickness": 0.3},
    "plate": {"density": 0, "thickness": 0} # Reference object
}

def get_nutrition(food_name):
    return NUTRITION_DATA.get(food_name.lower().replace(" ", "_"), None)

# Standard plate diameter in cm
STANDARD_PLATE_DIAMETER = 26.0 
