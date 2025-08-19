from django.shortcuts import render, redirect, get_object_or_404
from .models import Clients, Bank, CustomUser
from .form import ClientForm
from django.http import HttpResponse
# Create your views here.
import os
from docx import Document
from docx2pdf import convert


def add_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('just_page')

    else:
        form = ClientForm()
        
    
    return render(request, "index.html", {"form": form})




def just_page(request):
    client = Clients.objects.all()
    return (request, 'jp.html.html', {'client': client})


