
from django.db import models


class Book(models.Model):
    title = models.CharField('Название', max_length=200, default='')
    author = models.CharField('Автор', max_length=100)
    pub_date = models.DateField('Дата публикации')

    def __str__(self):
        return f"{self.title} - {self.author}"

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['pub_date', 'title']