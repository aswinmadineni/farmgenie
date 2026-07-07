import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load Model
model = load_model("core/final_model.h5", compile=False)   # Change path if needed

with open("core/class_names.txt") as f:
    class_names = [line.strip() for line in f]

# === FERTILIZER & TREATMENT RECOMMENDATIONS (PlantVillage) ===
FERTILIZER_DB = {
    "Tomato___healthy": {
        "message": "✅ Plant is Healthy",
        "fertilizers": ["Balanced NPK 10-10-10", "Organic Compost"],
        "tips": "Continue regular watering and sunlight"
    },
    "Tomato___Late_blight": {
        "message": "⚠️ Late Blight Detected",
        "fertilizers": ["Mancozeb", "Copper-based fungicide", "Potassium-rich fertilizer"],
        "tips": "Remove infected leaves, avoid overhead watering"
    },
    "Tomato___Early_blight": {
        "message": "⚠️ Early Blight Detected",
        "fertilizers": ["Chlorothalonil", "Neem oil", "Calcium nitrate"],
        "tips": "Improve air circulation, mulch around base"
    },
    "Tomato___Bacterial_spot": {
        "message": "⚠️ Bacterial Spot Detected",
        "fertilizers": ["Copper hydroxide", "Streptomycin (if allowed)"],
        "tips": "Use disease-free seeds, avoid wet leaves"
    },
    "Tomato___Leaf_Mold": {
        "message": "⚠️ Leaf Mold Detected",
        "fertilizers": ["Potassium fertilizer", "Fungicides like mancozeb"],
        "tips": "Increase ventilation, reduce humidity"
    },
    "Potato___healthy": {
        "message": "✅ Plant is Healthy",
        "fertilizers": ["Balanced NPK", "Organic manure"],
        "tips": "Good job!"
    },
    "Potato___Late_blight": {
        "message": "⚠️ Late Blight Detected",
        "fertilizers": ["Mancozeb", "Copper Oxychloride"],
        "tips": "Destroy infected plants quickly"
    },
    "Strawberry___healthy": {
        "message": "✅ Plant is Healthy",
        "fertilizers": ["Balanced fertilizer", "Compost"],
        "tips": "Maintain soil moisture"
    },
    "Strawberry___Leaf_scorch": {
        "message": "⚠️ Leaf Scorch Detected",
        "fertilizers": ["Potassium sulfate", "Foliar spray with micronutrients"],
        "tips": "Water properly, avoid drought stress"
    },
    # Default for unknown classes
    "default": {
        "message": "Disease Detected",
        "fertilizers": ["Consult local agriculture officer", "Get soil test done"],
        "tips": "Take clear photos and seek expert advice"
    }
}

def predict_disease(img_path):
    try:
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0

        prediction = model.predict(img_array, verbose=0)
        idx = np.argmax(prediction[0])
        disease = class_names[idx]
        confidence = float(prediction[0][idx]) * 100

        # Get recommendations
        rec = FERTILIZER_DB.get(disease, FERTILIZER_DB["default"])

        return {
            "disease": disease.replace("_", " "),
            "confidence": round(confidence, 2),
            "message": rec["message"],
            "fertilizers": rec["fertilizers"],
            "tips": rec["tips"]
        }
    except Exception as e:
        return {"error": str(e)}