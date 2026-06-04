from django.shortcuts import render, get_object_or_404
from .models import Book, Category, Member


def landing(request):
    featured_books = Book.objects.filter(is_available=True)[:6]
    total_books    = Book.objects.count()
    total_members  = Member.objects.count()
    total_category = Category.objects.count()
    context = {
        'featured_books': featured_books,
        'total_books':    total_books,
        'total_members':  total_members,
        'total_category': total_category,
    }
    return render(request, 'library/landing.html', context)


def katalog(request):
    books = Book.objects.filter(is_available=True)
    query = request.GET.get('q', '')
    kategori_id = request.GET.get('kategori', '')

    if query:
        books = books.filter(title__icontains=query) | \
                books.filter(author__icontains=query)
    if kategori_id:
        books = books.filter(category__id=kategori_id)

    categories = Category.objects.all()
    context = {
        'books':      books,
        'categories': categories,
        'query':      query,
        'kategori_id': kategori_id,
    }
    return render(request, 'library/katalog.html', context)


def detail_buku(request, pk):
    book = get_object_or_404(Book, pk=pk)
    related = Book.objects.filter(
        category=book.category, is_available=True
    ).exclude(pk=pk)[:4]
    return render(request, 'library/detail_buku.html', {
        'book': book,
        'related': related,
    })