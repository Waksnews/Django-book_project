from django.urls import path
from . import views 


urlpatterns=[
    path('', views.book_list, name='book-list'),#name is used in url in templates
    path('books/<slug:slug>',views.book_detail, name='book-detail'),
    path('saved', views.saved_books, name='saved-books')
]