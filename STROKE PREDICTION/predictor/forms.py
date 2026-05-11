from django import forms

class StrokeForm(forms.Form):
    # Choices for dropdown menus
    GENDER_CHOICES = [('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]
    MARRIED_CHOICES = [('Yes', 'Yes'), ('No', 'No')]
    WORK_CHOICES = [
        ('Private', 'Private'), 
        ('Self-employed', 'Self-employed'), 
        ('Govt_job', 'Govt_job'), 
        ('children', 'children'), 
        ('Never_worked', 'Never_worked')
    ]
    RESIDENCE_CHOICES = [('Urban', 'Urban'), ('Rural', 'Rural')]
    SMOKING_CHOICES = [
        ('formerly smoked', 'formerly smoked'), 
        ('never smoked', 'never smoked'), 
        ('smokes', 'smokes'), 
        ('Unknown', 'Unknown')
    ]

    # Form Fields
    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    age = forms.FloatField(label="Age")
    hypertension = forms.ChoiceField(choices=[(0, 'No'), (1, 'Yes')])
    heart_disease = forms.ChoiceField(choices=[(0, 'No'), (1, 'Yes')])
    ever_married = forms.ChoiceField(choices=MARRIED_CHOICES)
    work_type = forms.ChoiceField(choices=WORK_CHOICES)
    residence_type = forms.ChoiceField(choices=RESIDENCE_CHOICES)
    avg_glucose_level = forms.FloatField(label="Average Glucose Level")
    bmi = forms.FloatField(label="BMI")
    smoking_status = forms.ChoiceField(choices=SMOKING_CHOICES)