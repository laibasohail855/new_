from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from .models import Book


# Blog Views
def blog_list(request):
    return HttpResponse("All blog posts")


def blog_year(request, year):
    return HttpResponse(f"Blog posts for year {year}")


def blog_month(request, year, month):
    return HttpResponse(f"Blog posts for {year}/{month}")


def blog_detail(request, slug):
    return HttpResponse(f"Blog post details: {slug}")


# Book Views
def book_list(request):
    books = Book.objects.all()
    return render(request, 'ABD/book_list.html', {'books': books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'ABD/book_detail.html', {'book': book})


def book_update(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.description = request.POST.get('description')
        book.save()
        return redirect('book_detail', book_id=book.id)

    return render(request, 'ABD/book_update.html', {'book': book})


def book_delete(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'ABD/book_delete.html', {'book': book})
