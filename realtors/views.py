from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import RealtorProfile
from .forms import RealtorProfileForm
from reviews.models import Review


def realtor_list_view(request):
    """Список риелторов"""
    realtors = RealtorProfile.objects.filter(
        is_active=True,
        user__role='realtor'
    ).select_related('user')
    
    return render(request, 'realtors/realtor_list.html', {'realtors': realtors})


def realtor_detail_view(request, pk):
    """Детальная страница риелтора"""
    realtor = get_object_or_404(RealtorProfile, pk=pk)
    reviews = Review.objects.filter(realtor=realtor).select_related('author')
    managed_apartments = realtor.user.managed_apartments.filter(status='active')
    
    return render(request, 'realtors/realtor_detail.html', {
        'realtor': realtor,
        'reviews': reviews,
        'managed_apartments': managed_apartments,
    })


@login_required
def realtor_dashboard_view(request):
    """Панель управления риелтора"""
    if request.user.role != 'realtor':
        messages.error(request, 'Доступ только для риелторов!')
        return redirect('home')
    
    profile, created = RealtorProfile.objects.get_or_create(user=request.user)
    reviews = Review.objects.filter(realtor=profile).select_related('author')
    managed_apartments = request.user.managed_apartments.all()
    
    return render(request, 'realtors/dashboard.html', {
        'profile': profile,
        'reviews': reviews,
        'managed_apartments': managed_apartments,
    })


@login_required
def realtor_edit_view(request):
    """Редактирование профиля риелтора"""
    if request.user.role != 'realtor':
        messages.error(request, 'Доступ только для риелторов!')
        return redirect('home')
    
    profile, created = RealtorProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = RealtorProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль риелтора обновлён!')
            return redirect('realtor_dashboard')
    else:
        form = RealtorProfileForm(instance=profile)
    
    return render(request, 'realtors/edit_profile.html', {'form': form})
