from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count
from django.views.decorators.http import require_POST
from .models import Dish, Category
from .Forms import DishForm


def dish_list(request):
    q = request.GET.get('q', '')
    cat = request.GET.get('cat', '')
    veg = request.GET.get('veg', '')
    sort = request.GET.get('sort', '')

    dishes = Dish.objects.select_related('category', 'added_by').annotate(like_count=Count('likes'))
    if q:
        dishes = dishes.filter(name__icontains=q)
    if cat:
        dishes = dishes.filter(category_id=cat)
    if veg == '1':
        dishes = dishes.filter(is_veg=True)
    if sort == 'top':
        dishes = dishes.order_by('-like_count', '-created_at')
    elif sort == 'cheap':
        dishes = dishes.order_by('price')

    star = (Dish.objects.annotate(like_count=Count('likes'))
            .filter(like_count__gt=0).order_by('-like_count').first())

    return render(request, 'dishes/dish_list.html', {
        'dishes': dishes, 'categories': Category.objects.all(),
        'q': q, 'cat': cat, 'veg': veg, 'sort': sort, 'star': star,
    })


def dish_detail(request, pk):
    dish = get_object_or_404(Dish, pk=pk)
    return render(request, 'dishes/dish_detail.html', {'dish': dish})


@login_required
def dish_create(request):
    form = DishForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        dish = form.save(commit=False)
        dish.added_by = request.user
        dish.save()
        messages.success(request, 'Yummy! Dish added 🎉')
        return redirect('dish_list')
    return render(request, 'dishes/dish_form.html', {'form': form, 'heading': 'Add a Dish'})


@login_required
def dish_update(request, pk):
    dish = get_object_or_404(Dish, pk=pk, added_by=request.user)  # only owner can edit
    form = DishForm(request.POST or None, request.FILES or None, instance=dish)
    if form.is_valid():
        form.save()
        messages.success(request, 'Dish updated!')
        return redirect('dish_detail', pk=pk)
    return render(request, 'dishes/dish_form.html', {'form': form, 'heading': 'Edit Dish'})


@login_required
def dish_delete(request, pk):
    dish = get_object_or_404(Dish, pk=pk, added_by=request.user)
    if request.method == 'POST':
        dish.delete()
        messages.success(request, 'Dish removed.')
        return redirect('dish_list')
    return render(request, 'dishes/dish_confirm_delete.html', {'dish': dish})


@login_required
@require_POST
def dish_like(request, pk):
    dish = get_object_or_404(Dish, pk=pk)
    if request.user in dish.likes.all():
        dish.likes.remove(request.user)      # unlike
    else:
        dish.likes.add(request.user)         # like
    return redirect(request.META.get('HTTP_REFERER') or 'dish_list')


def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Welcome to Canteen Buzz! 🍽️')
        return redirect('dish_list')
    return render(request, 'registration/signup.html', {'form': form})
# dish_create


