from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review
from .forms import ReviewForm
from realtors.models import RealtorProfile


@login_required
def create_review_view(request, realtor_pk):
    """Создание отзыва на риелтора"""
    realtor = get_object_or_404(RealtorProfile, pk=realtor_pk)
    
    if request.user == realtor.user:
        messages.error(request, 'Нельзя оставить отзыв на себя!')
        return redirect('realtor_detail', pk=realtor_pk)
    
    if Review.objects.filter(author=request.user, realtor=realtor).exists():
        messages.warning(request, 'Вы уже оставили отзыв этому риелтору!')
        return redirect('realtor_detail', pk=realtor_pk)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.author = request.user
            review.realtor = realtor
            review.save()
            messages.success(request, 'Отзыв добавлен!')
            return redirect('realtor_detail', pk=realtor_pk)
    else:
        form = ReviewForm()
    
    return render(request, 'reviews/create_review.html', {
        'form': form,
        'realtor': realtor,
    })


@login_required
def edit_review_view(request, pk):
    """Редактирование отзыва"""
    review = get_object_or_404(Review, pk=pk, author=request.user)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            messages.success(request, 'Отзыв обновлён!')
            return redirect('realtor_detail', pk=review.realtor.pk)
    else:
        form = ReviewForm(instance=review)
    
    return render(request, 'reviews/edit_review.html', {
        'form': form,
        'review': review,
    })


@login_required
def delete_review_view(request, pk):
    """Удаление отзыва"""
    review = get_object_or_404(Review, pk=pk, author=request.user)
    realtor_pk = review.realtor.pk
    
    if request.method == 'POST':
        review.delete()
        messages.success(request, 'Отзыв удалён!')
        return redirect('realtor_detail', pk=realtor_pk)
    
    return render(request, 'reviews/delete_review.html', {'review': review})
