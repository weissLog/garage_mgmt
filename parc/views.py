# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Car, Motorcycle
from .forms import CarForm, MotorcycleForm

def home(request):
    return render(request, 'home.html')

# Car Views
def car_list(request):
    cars = Car.objects.all()
    return render(request, 'car/car_list.html', {'cars': cars})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'car/car_detail.html', {'car': car})

def car_create(request):
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parc:car_list')
    else:
        form = CarForm()
    return render(request, 'car/car_form.html', {'form': form, 'title': 'Add Car'})

def car_update(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = CarForm(request.POST, instance=car)
        if form.is_valid():
            form.save()
            return redirect('parc:car_detail', pk=car.pk)
    else:
        form = CarForm(instance=car)
    return render(request, 'car/car_form.html', {'form': form, 'title': 'Edit Car'})

def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        car.delete()
        return redirect('parc:car_list')
    return render(request, 'car/car_confirm_delete.html', {'car': car})

# Motorcycle Views
def motorcycle_list(request):
    motorcycles = Motorcycle.objects.all()
    return render(request, 'moto/motorcycle_list.html', {'motorcycles': motorcycles})

def motorcycle_detail(request, pk):
    motorcycle = get_object_or_404(Motorcycle, pk=pk)
    return render(request, 'moto/motorcycle_detail.html', {'motorcycle': motorcycle})

def motorcycle_create(request):
    if request.method == 'POST':
        form = MotorcycleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parc:motorcycle_list')
    else:
        form = MotorcycleForm()
    return render(request, 'moto/motorcycle_form.html', {'form': form, 'title': 'Add Motorcycle'})

def motorcycle_update(request, pk):
    motorcycle = get_object_or_404(Motorcycle, pk=pk)
    if request.method == 'POST':
        form = MotorcycleForm(request.POST, instance=motorcycle)
        if form.is_valid():
            form.save()
            return redirect('parc:motorcycle_detail', pk=motorcycle.pk)
    else:
        form = MotorcycleForm(instance=motorcycle)
    return render(request, 'moto/motorcycle_form.html', {'form': form, 'title': 'Edit Motorcycle'})

def motorcycle_delete(request, pk):
    motorcycle = get_object_or_404(Motorcycle, pk=pk)
    if request.method == 'POST':
        motorcycle.delete()
        return redirect('parc:motorcycle_list')
    return render(request, 'moto/motorcycle_confirm_delete.html', {'motorcycle': motorcycle})