from django.contrib import admin

from books.models import Book


class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'pub_date',)


admin.site.register(Book, BookAdmin)
