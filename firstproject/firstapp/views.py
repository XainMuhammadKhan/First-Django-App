from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .foms import ReservationForm
# Create your views here.

def hello_world(request):
    return HttpResponse("O paen ki haal aen?")

class HelloKarachi(View):
    def get(self,request):
        return HttpResponse("karachi chal")
    
def home(request):
    form = ReservationForm()

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save
            return HttpResponse("Success!")
        
    return render(request, 'index.html', {'form':form})