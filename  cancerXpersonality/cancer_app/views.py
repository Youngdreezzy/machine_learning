from django.shortcuts import render
import joblib
from django.contrib import messages
import numpy as np



scaler = joblib.load("cancer_app/ml_model/scaler.pkl")
pca = joblib.load("cancer_app/ml_model/pca.pkl")
model = joblib.load("cancer_app/ml_model/cancer_model.pkl")

def cancer_home(request):
    result = None   
    prediction = None
    if request.method == "POST":
        data = request.POST

        features = np.array([
            float(data.get("radius_mean")),
            float(data.get("texture_mean")),
            float(data.get("perimeter_mean")),
            float(data.get("area_mean")),
            float(data.get("compactness_mean")),
            float(data.get("concavity_mean")),
            float(data.get("concave points_mean")),
            float(data.get("radius_se")),
            float(data.get("perimeter_se")),
            float(data.get("area_se")),
            float(data.get("concave points_se")),
            float(data.get("radius_worst")),
            float(data.get("texture_worst")),
            float(data.get("perimeter_worst")),
            float(data.get("area_worst")),
            float(data.get("compactness_worst")),
            float(data.get("concavity_worst")),
            float(data.get("concave points_worst")),
        ]).reshape(1, -1)


        scaled = scaler.transform(features)
        reduced = pca.transform(scaled)


        prediction = model.predict(reduced)[0]

        if prediction == 1:
            result = "The patient is likely to have a Malignant tumor."
        else:
            result = "The patient is likely to be Malignant-free(Benign)"

        messages.success(request, result)

        return render(request, "index.html", {"prediction": prediction, "result": result})
        
        



    return render(request, "index.html")


