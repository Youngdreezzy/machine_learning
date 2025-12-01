# from django.shortcuts import render
# import joblib
# from django.contrib import messages
# import numpy as np



# model = joblib.load("personality_app/ml2_model/personality_model.pkl")

# def personality_home(request):
#     prediction = None
#     result = None

#     if request.method == "POST":
#         data = request.POST


#         features = np.array([[
#             float(data.get("Time_spent_Alone")),
#             float(data.get("Stage_fear")),
#             float(data.get("Social_event_attendance")),
#             float(data.get("Going_outside")),
#             float(data.get("Drained_after_socializing")),
#             float(data.get("Friends_circle_size")),
#             float(data.get("Post_frequency")),
#         ]]).reshape(1, -1)

#         prediction = model.predict(features)[0]


#         personality_map = {
#             0: "introvert",
#             1: "extrovert",
#         }

#         result = f"This human is likely to be an {personality_map.get(prediction, 'Unknown')}"

#         messages.success(request, result)

#         return render(request, "personality.html", {
#             "result": result,
#             "prediction": prediction,
#         })

#     return render(request, "personality.html")





from django.shortcuts import render
import joblib
from django.contrib import messages
import numpy as np


model = joblib.load("personality_app/ml2_model/personality_model.pkl")

# Validation
VALID_RANGES = {
    "Time_spent_Alone": (0, 24),
    "Stage_fear": (0, 1),
    "Social_event_attendance": (0, 10),
    "Going_outside": (0, 7),
    "Drained_after_socializing": (0, 1),
    "Friends_circle_size": (0, 15),
    "Post_frequency": (0, 10),
}

def personality_home(request):
    if request.method == "POST":
        data = request.POST
        cleaned_values = []
        error_list = []  

        for feature, (low, high) in VALID_RANGES.items():
            raw_value = data.get(feature)

            if raw_value is None or raw_value == "":
                error_list.append(f"{feature} is required.")
                continue


            try:
                value = float(raw_value)
            except ValueError:
                error_list.append(f"{feature} must be a valid number.")
                continue


            if value < low or value > high:
                error_list.append(
                    f"{feature} must be between {low} and {high}. You entered {value}."
                )
                continue

            cleaned_values.append(value)


        if error_list:
            for err in error_list:
                messages.error(request, err)
            return render(request, "personality.html")

        features = np.array([cleaned_values])

        prediction = model.predict(features)[0]

        personality_map = {
            0: "introvert",
            1: "extrovert",
        }

        result = f"This human is likely to be an {personality_map.get(prediction, 'Unknown')}"
        messages.success(request, result)

        return render(request, "personality.html")

    return render(request, "personality.html")

