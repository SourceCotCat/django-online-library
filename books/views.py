from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Book
from datetime import datetime

def books_list(request):
    books = Book.objects.all().order_by('pub_date', 'title')
    all_dates = list(Book.objects.values_list('pub_date', flat=True).distinct().order_by('pub_date'))
    paginator = Paginator(books, 6)  # Show 6 books per page
    page = request.GET.get('page')
    try:
        books = paginator.page(page)
    except PageNotAnInteger:
        books = paginator.page(1)
    except EmptyPage:
        books = paginator.page(paginator.num_pages)
    return render(request, 'books/books_list.html', {
        'books': books,
        'all_dates': all_dates
    })

def books_by_date(request, pub_date):
    try:
        pub_date = datetime.strptime(pub_date, "%Y-%m-%d").date()
    except ValueError:
        return render(request, 'books/books_list.html', {
            'error': f'Неверный формат даты: {pub_date}'
        })

    books = Book.objects.filter(pub_date=pub_date).order_by('title')
    all_dates = list(Book.objects.values_list('pub_date', flat=True).distinct().order_by('pub_date'))

    prev_date = None
    next_date = None
    if pub_date in all_dates:
        current_index = all_dates.index(pub_date)
        if current_index > 0:
            prev_date = all_dates[current_index - 1]
        if current_index < len(all_dates) - 1:
            next_date = all_dates[current_index + 1]

    paginator = Paginator(books, 6)  # Show 6 books per page
    page = request.GET.get('page')
    try:
        books = paginator.page(page)
    except PageNotAnInteger:
        books = paginator.page(1)
    except EmptyPage:
        books = paginator.page(paginator.num_pages)

    return render(request, 'books/books_list.html', {
        'books': books,
        'current_date': pub_date,
        'prev_date': prev_date,
        'next_date': next_date,
    })

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    all_dates = list(Book.objects.values_list('pub_date', flat=True).distinct().order_by('pub_date'))
    prev_date = None
    next_date = None
    if book.pub_date in all_dates:
        current_index = all_dates.index(book.pub_date)
        if current_index > 0:
            prev_date = all_dates[current_index - 1]
        if current_index < len(all_dates) - 1:
            next_date = all_dates[current_index + 1]
    return render(request, 'books/detail.html', {
        'book': book,
        'prev_date': prev_date,
        'next_date': next_date,
    })