from django.shortcuts import render
from django.http import HttpResponse
from .forms import RegisterParceForm
from.models import Parcel
colis_data=["Colis 1","Colis 2","Colis 3","Colis 4"]
# Create your views here.
def accueil(request):
    nb_colis= len(Parcel.objects.all())    
    nom_entrepot=" pavel "
    return render(request,'index.html',context={'nb_colis':nb_colis,'nom_entrepot':nom_entrepot})


def parcels_page(request):
    return render(request,"parcels.html",context={'colis':Parcel.objects.all()})


def add_parcel_page(request):
    if request.method=='POST':
        form = RegisterParceForm(request.POST)
        if form.is_valid():
             form.save()
             return HttpResponse("Enregistrement ok")
           
    else:
        form=RegisterParceForm()
    return render(request,"add_parcel.html",context={'form':form})


from django.shortcuts import render
from .models import Parcel

def tracking_page(request):
    parcel = None
    if request.method == 'POST':
        tracking_number = request.POST.get('tracking_number')
        try:
            parcel = Parcel.objects.get(tracking_number=tracking_number)
        except Parcel.DoesNotExist:
            parcel = None

    return render(request, 'tracking.html', {'parcel': parcel})  