from django.shortcuts import render, get_object_or_404
from .models import News, Category

def news_list(request):
    category_id = request.GET.get('category')
    categories = Category.objects.all()

    if category_id:
        news_list = News.objects.filter(category_id=category_id).order_by('-pub_date')
        selected_category = int(category_id)
    else:
        news_list = News.objects.all().order_by('-pub_date')
        selected_category = None

    context = {
        'news_list': news_list,
        'categories': categories,
        'selected_category': selected_category,
    }
    return render(request, 'news/news_list.html', context)

def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'news': news_item})

def about(request):
    categories = Category.objects.all()
    return render(request, 'news/about.html', {'categories': categories})
