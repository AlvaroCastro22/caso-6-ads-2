from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request,"inicio/index.html")

def reserva(request):
    return render(request,'inicio/reserva.html')

def admin(request):
    return render(request,'inicio/admin.html')