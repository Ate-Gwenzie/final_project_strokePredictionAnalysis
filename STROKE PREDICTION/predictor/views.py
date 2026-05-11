import os
import pickle
import pandas as pd
from django.shortcuts import render
from django.conf import settings
from .forms import StrokeForm

# 1. STANDALONE HOME FUNCTION (Move this outside)
def home(request):
    """Render the main landing page of the Stroke Prediction System"""
    return render(request, 'base.html')

# 2. STANDALONE PREDICT FUNCTION
def predict(request):
    result = None
    form = StrokeForm()
    
    if request.method == 'POST':
        form = StrokeForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            
            # This expands your 10 inputs into the 16 features expected by XGBoost
            input_dict = {
                'age': float(data['age']),
                'hypertension': int(data['hypertension']),
                'heart_disease': int(data['heart_disease']),
                'avg_glucose_level': float(data['avg_glucose_level']),
                'bmi': float(data['bmi']),
                'gender_Female': 1 if data['gender'] == 'Female' else 0,
                'gender_Male': 1 if data['gender'] == 'Male' else 0,
                'gender_Other': 1 if data['gender'] == 'Other' else 0,
                'ever_married_No': 1 if data['ever_married'] == 'No' else 0,
                'ever_married_Yes': 1 if data['ever_married'] == 'Yes' else 0,
                'Residence_type_Rural': 1 if data['residence_type'] == 'Rural' else 0,
                'Residence_type_Urban': 1 if data['residence_type'] == 'Urban' else 0,
                'smoking_status_Unknown': 1 if data['smoking_status'] == 'Unknown' else 0,
                'smoking_status_formerly smoked': 1 if data['smoking_status'] == 'formerly smoked' else 0,
                'smoking_status_never smoked': 1 if data['smoking_status'] == 'never smoked' else 0,
                'smoking_status_smokes': 1 if data['smoking_status'] == 'smokes' else 0,
            }

            input_df = pd.DataFrame([input_dict])
            MODEL_PATH = os.path.join(settings.BASE_DIR, 'stroke_model.pkl')
            
            try:
                with open(MODEL_PATH, 'rb') as f:
                    model = pickle.load(f)
                prediction = model.predict(input_df)[0]
                result = "High Risk of Stroke" if prediction == 1 else "Low Risk of Stroke"
            except Exception as e:
                result = f"Prediction Error: {e}"

    return render(request, 'predict.html', {'form': form, 'result': result})

def view_data(request):
    """Fetches the entire processed CSV and displays it"""
    csv_path = os.path.join(settings.BASE_DIR, 'cleaned_stroke_data.csv')
    try:
        df = pd.read_csv(csv_path)
        # We render the full dataframe now
        data_html = df.to_html(classes='table table-striped table-hover', index=False, table_id="dataset-table")
    except FileNotFoundError:
        data_html = "<p class='text-danger'>Error: CSV file not found.</p>"
    
    return render(request, 'data_view.html', {'data_table': data_html})