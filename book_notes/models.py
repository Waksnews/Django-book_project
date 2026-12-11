from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=80, unique=True)

    def __str__(self):
        return self.name



class Book(models.Model):
    title=models.CharField(max_length=150)
    author=models.CharField(max_length=120)
    slug=models.SlugField(unique=True)
    cover=models.ImageField(upload_to="books",blank=True,null=True)
    category=models.ForeignKey(Category, on_delete=models.SET_NULL,null=True,related_name='books')

    def __str__(self):
        return self.title

class Note(models.Model):
    reader_name=models.CharField(max_length=100)
    body=models.TextField(max_length=500)
    book=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='notes')

    def __str__(self):
        return self.reader_name



