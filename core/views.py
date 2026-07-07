from django.shortcuts import render
from .predict import predict_disease
from django.core.files.storage import FileSystemStorage
def home(request):
    return render(request,'home.html')
def detect(r):
    return render(r,'detect.html')
def result(p):
    return render(p,'result.html')
def fertilizers(f):
    return render(f,'fertilizers.html')




def recommend(request):
    crops = ""
    combo = ""

    if request.method == "POST":
        soil = request.POST['soil']
        season = request.POST['season']
        water = request.POST['water']

        # BLACK SOIL
        if soil == "Black Soil" and season == "Kharif" and water == "High":
            crops = "Cotton, Soybean, Sugarcane"
            combo = "Cotton + Red Gram, Soybean + Maize"

        elif soil == "Black Soil" and season == "Rabi" and water == "Medium":
            crops = "Wheat, Gram, Sunflower"
            combo = "Wheat + Mustard, Gram + Coriander"

        elif soil == "Black Soil" and season == "Summer" and water == "Low":
            crops = "Maize, Bajra"
            combo = "Maize + Beans"

        # RED SOIL
        elif soil == "Red Soil" and season == "Kharif" and water == "Medium":
            crops = "Groundnut, Millets, Pulses"
            combo = "Groundnut + Castor, Millets + Pulses"

        elif soil == "Red Soil" and season == "Rabi" and water == "Low":
            crops = "Bengal Gram, Wheat"
            combo = "Wheat + Peas"

        elif soil == "Red Soil" and season == "Summer" and water == "High":
            crops = "Tomato, Chilli"
            combo = "Tomato + Onion, Chilli + Coriander"

        # CLAY SOIL
        elif soil == "Clay Soil" and season == "Kharif" and water == "High":
            crops = "Rice, Sugarcane, Banana"
            combo = "Rice + Green Gram, Banana + Turmeric"

        elif soil == "Clay Soil" and season == "Rabi" and water == "Medium":
            crops = "Wheat, Maize"
            combo = "Wheat + Mustard"

        elif soil == "Clay Soil" and season == "Summer" and water == "Low":
            crops = "Millets, Pulses"
            combo = "Millets + Cowpea"

        # SANDY SOIL
        elif soil == "Sandy Soil" and season == "Kharif" and water == "Low":
            crops = "Groundnut, Bajra"
            combo = "Groundnut + Bajra"

        elif soil == "Sandy Soil" and season == "Rabi" and water == "Medium":
            crops = "Watermelon, Maize"
            combo = "Maize + Cowpea"

        elif soil == "Sandy Soil" and season == "Summer" and water == "High":
            crops = "Coconut, Banana"
            combo = "Coconut + Banana"

        else:
            crops = "Rice, Wheat, Maize"
            combo = "Rice + Green Gram"

    return render(request, 'recommend.html',
                  {'crops': crops, 'combo': combo})

def contact(c):
    return render(c,'contact.html')



def detect(request):

    result = ""

    if request.method == "POST" and request.FILES.get("image"):

        image = request.FILES["image"]

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)

        image_path = fs.path(filename)

        result = predict_disease(image_path)

    return render(request, "detect.html", {"result": result})