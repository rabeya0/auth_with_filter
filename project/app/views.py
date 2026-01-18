from django.shortcuts import render, redirect
from app.models import *

def home(r):
    return render(r,'home.html')

def statuslist(r):
    pending=projectmodel.objects.filter(status='pending')
    ongoing=projectmodel.objects.filter(status='ongoing')
    completed=projectmodel.objects.filter(status='completed')

    std=r.GET.get('status')
    if std:
        selected_data=projectmodel.objects.filter(status=std)
    else:
        selected_data=projectmodel.objects.all()
    context={
        'pending':pending,
        'ongoing':ongoing,
        'completed':completed,
        'selected_data':selected_data,
        'std_data':std,
    }

    return render(r,'statuslist.html',context)