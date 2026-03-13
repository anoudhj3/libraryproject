from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="books.index"),
    path('listbooks/', views.list_books, name="books.list_books"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('<int:bookId>/', views.viewbook, name="books.viewbook"),
]