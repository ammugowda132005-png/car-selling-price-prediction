from django.shortcuts import render
import pickle
import numpy as np
import matplotlib.pyplot as plt

from django.conf import settings
from .forms import  selling_priceForm
from .models import Prediction
import os

#loading the model
model_path = os.path.join(
    settings.BASE_DIR,
    'prediction_app',
    'model',
    'car_model.pkl'
)
 
model = pickle.load(open(model_path, 'rb'))

def home(request):
    form = selling_priceForm()
    return render(request, 'prediction_app/home.html', {'form': form})

def selling_price(request):
    if request.method == 'POST':
        form = selling_priceForm(request.POST)
        
        if form.is_valid():
            km = form.cleaned_data['km_driven']

            km_array = np.array(km).reshape(-1,1)
            selling_price = model.predict(km_array)[0][0]

            Prediction.objects.create(
                km_driven = km,
                selling_price = selling_price
            )

            x_range = np.linspace(0, 15, 100)
            y_pred = model.predict(x_range.reshape(-1,1))

            plt.figure(figsize=(5, 5))
            plt.plot(x_range,y_pred)
            plt.scatter(km, selling_price, marker='+', c='purple')
            plt.xlabel('km_driven')
            plt.ylabel('selling_price')
            plt.title('Linear Regression Line')

            plot_path = os.path.join(
                settings.MEDIA_ROOT,
                'selling_price.png'
            )

            plt.savefig(plot_path)
            plt.close()

            context = {
                'selling_price' : round(selling_price, 2),
                'km_driven' : km ,
                'plot_url' : settings.MEDIA_URL + 'selling_price.png'
            }

            return render(request, 'prediction_app/result.html', context)
        return render(request, 'prediction_app/home.html', {'form':form})