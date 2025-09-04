from django.shortcuts import render,redirect
from django.contrib import messages
from aidemenage.models import Inscription

def index(request):
    return render(request,"aidemenage/menage.html")

def inscription(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        adresse = request.POST.get("adresse")
        telephone = request.POST.get("telephone")
        
        Inscription.objects.create (
            nom=nom,
            prenom=prenom,
            email=email,
            adresse=adresse,
            telephone=telephone,
        )
        messages.success(request,"VOTRE INSCRIPTION A ETE VALIDE")
        return redirect("/")
    return render(request,"aidemenage/menage.html")
