from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse


def blog_list(request):
    print("All blog posts")
    return HttpResponse("All blog posts")


def blog_year(request, year):
    print("Year:", year)
    return HttpResponse(f"Blog posts for year {year}")


def blog_month(request, year, month):
    print("Year:", year)
    print("Month:", month)

    return HttpResponse(
        f"Blog posts for {year}/{month}"
    )


def blog_detail(request, slug):
    print("Slug:", slug)
    return HttpResponse(f"Blog post details: {slug}")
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
