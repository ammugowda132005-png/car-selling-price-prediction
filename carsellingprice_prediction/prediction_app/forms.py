from django import forms

class selling_priceForm(forms.Form):
    km_driven = forms.FloatField(
        label = 'km_driven')
    
