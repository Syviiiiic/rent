from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Apartment, ApartmentImage
from .forms import ApartmentForm, ApartmentImageForm, ApartmentFilterForm
from realtors.models import RealtorProfile


def home_view(request):
    """Главная страница"""
    apartments = Apartment.objects.filter(status='active').select_related('owner')[:6]
    return render(request, 'apartments/home.html', {'apartments': apartments})


def apartment_list_view(request):
    """Список квартир с фильтрацией"""
    apartments = Apartment.objects.filter(status='active').select_related('owner')
    filter_form = ApartmentFilterForm(request.GET)
    
    if filter_form.is_valid():
        city = filter_form.cleaned_data.get('city')
        rooms = filter_form.cleaned_data.get('rooms')
        price_min = filter_form.cleaned_data.get('price_min')
        price_max = filter_form.cleaned_data.get('price_max')
        area_min = filter_form.cleaned_data.get('area_min')
        area_max = filter_form.cleaned_data.get('area_max')
        has_furniture = filter_form.cleaned_data.get('has_furniture')
        has_appliances = filter_form.cleaned_data.get('has_appliances')
        pets_allowed = filter_form.cleaned_data.get('pets_allowed')
        
        if city:
            apartments = apartments.filter(city__icontains=city)
        if rooms:
            apartments = apartments.filter(rooms=rooms)
        if price_min:
            apartments = apartments.filter(price__gte=price_min)
        if price_max:
            apartments = apartments.filter(price__lte=price_max)
        if area_min:
            apartments = apartments.filter(area__gte=area_min)
        if area_max:
            apartments = apartments.filter(area__lte=area_max)
        if has_furniture:
            apartments = apartments.filter(has_furniture=True)
        if has_appliances:
            apartments = apartments.filter(has_appliances=True)
        if pets_allowed:
            apartments = apartments.filter(pets_allowed=True)
    
    return render(request, 'apartments/apartment_list.html', {
        'apartments': apartments,
        'filter_form': filter_form,
    })


def apartment_detail_view(request, pk):
    """Детальная страница квартиры"""
    apartment = get_object_or_404(Apartment, pk=pk)
    images = apartment.images.all()
    return render(request, 'apartments/apartment_detail.html', {
        'apartment': apartment,
        'images': images,
    })


@login_required
def apartment_create_view(request):
    """Создание новой квартиры"""
    if request.user.role not in ['owner', 'client']:
        messages.error(request, 'Только владельцы могут размещать квартиры!')
        return redirect('home')
    
    if request.method == 'POST':
        form = ApartmentForm(request.POST)
        image_form = ApartmentImageForm(request.POST, request.FILES)
        if form.is_valid():
            apartment = form.save(commit=False)
            apartment.owner = request.user
            apartment.save()
            
            if image_form.is_valid() and request.FILES.get('image'):
                img = image_form.save(commit=False)
                img.apartment = apartment
                img.is_main = True
                img.save()
            
            messages.success(request, 'Квартира успешно добавлена!')
            return redirect('apartment_detail', pk=apartment.pk)
    else:
        form = ApartmentForm()
        image_form = ApartmentImageForm()
    
    return render(request, 'apartments/apartment_form.html', {
        'form': form,
        'image_form': image_form,
        'title': 'Добавить квартиру',
    })


@login_required
def apartment_edit_view(request, pk):
    """Редактирование квартиры"""
    apartment = get_object_or_404(Apartment, pk=pk, owner=request.user)
    
    if request.method == 'POST':
        form = ApartmentForm(request.POST, instance=apartment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Квартира обновлена!')
            return redirect('apartment_detail', pk=apartment.pk)
    else:
        form = ApartmentForm(instance=apartment)
    
    return render(request, 'apartments/apartment_form.html', {
        'form': form,
        'title': 'Редактировать квартиру',
        'apartment': apartment,
    })


@login_required
def apartment_delete_view(request, pk):
    """Удаление квартиры"""
    apartment = get_object_or_404(Apartment, pk=pk, owner=request.user)
    if request.method == 'POST':
        apartment.delete()
        messages.success(request, 'Квартира удалена!')
        return redirect('my_apartments')
    return render(request, 'apartments/apartment_confirm_delete.html', {'apartment': apartment})


@login_required
def my_apartments_view(request):
    """Мои квартиры"""
    apartments = Apartment.objects.filter(owner=request.user)
    return render(request, 'apartments/my_apartments.html', {'apartments': apartments})


@login_required
def add_image_view(request, pk):
    """Добавить фото к квартире"""
    apartment = get_object_or_404(Apartment, pk=pk, owner=request.user)
    
    if request.method == 'POST':
        image_form = ApartmentImageForm(request.POST, request.FILES)
        if image_form.is_valid() and request.FILES.get('image'):
            img = image_form.save(commit=False)
            img.apartment = apartment
            img.save()
            messages.success(request, 'Фото добавлено!')
            return redirect('apartment_detail', pk=apartment.pk)
    else:
        image_form = ApartmentImageForm()
    
    return render(request, 'apartments/add_image.html', {
        'form': image_form,
        'apartment': apartment,
    })
