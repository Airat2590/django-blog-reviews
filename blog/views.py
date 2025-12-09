from django.shortcuts import render, redirect
from .models import Review
from .forms import ReviewForm

# Заглушка для постов блога
posts = [
    {'title': 'Первый пост', 'date': '01.01.2025', 'content': 'Привет, мир! Это мой блог.'},
    {'title': 'О Django', 'date': '02.01.2025', 'content': 'Django позволяет создавать сайты очень быстро.'}
]

def home(request):
    return render(request, 'blog/home.html', {'posts': posts, 'title': 'Главная'})

def about(request):
    return render(request, 'blog/about.html', {'title': 'О нас'})

def post_detail(request):
    return render(request, 'blog/post.html', {'title': 'Пост'})

def reviews_page(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('reviews') # Перезагрузка страницы
    else:
        form = ReviewForm()
    
    # Показываем только те, где галочка "Проверено" = True
    reviews = Review.objects.filter(is_checked=True).order_by('-created_at')
    
    return render(request, 'blog/reviews.html', {'form': form, 'reviews': reviews, 'title': 'Отзывы'})