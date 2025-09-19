from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.books_list, name='books_list'),
    path('<str:pub_date>/', views.books_by_date, name='books_by_date'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
]
