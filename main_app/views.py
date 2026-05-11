from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cat, Feeding
from .forms import CatForm, FeedingForm

def home(request):
    return render(request, 'main_app/home.html')

def about(request):
    return render(request, 'main_app/about.html')

@login_required
def cats_index(request):
    cats = Cat.objects.all()
    return render(request, 'cats/index.html', {
        'cats': cats
    })

@login_required
def cats_detail(request, cat_id):
    cat = Cat.objects.get(id=cat_id)
    feeding_form = FeedingForm()

    return render(request, 'cats/detail.html', {
        'cat': cat,
        'feeding_form': feeding_form
    })

@login_required
def cat_create(request):
    if request.method == 'POST':
        form = CatForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = CatForm()

    return render(request, 'cats/form.html', {
        'form': form
    })

@login_required
def cat_update(request, cat_id):
    cat = Cat.objects.get(id=cat_id)

    if request.method == 'POST':
        form = CatForm(request.POST, instance=cat)

        if form.is_valid():
            form.save()
            return redirect('detail', cat_id=cat.id)

    else:
        form = CatForm(instance=cat)

    return render(request, 'cats/form.html', {
        'form': form
    })

@login_required
def cat_delete(request, cat_id):
    Cat.objects.get(id=cat_id).delete()
    return redirect('index')

@login_required
def add_feeding(request, cat_id):
    form = FeedingForm(request.POST)

    if form.is_valid():
        new_feeding = form.save(commit=False)
        new_feeding.cat_id = cat_id
        new_feeding.save()

    return redirect('detail', cat_id=cat_id)

@login_required
def feeding_delete(request, feeding_id):
    feeding = Feeding.objects.get(id=feeding_id)
    cat_id = feeding.cat.id
    feeding.delete()
    return redirect('detail', cat_id=cat_id)