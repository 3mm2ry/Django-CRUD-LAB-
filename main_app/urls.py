
from django.urls import path
from . import views


urlpatterns = [
    # Homepage
    path('home/', views.homepage),

    # Book URLs
    path('books/', views.BookListView.as_view()),
    path('books/<int:id>/', views.book_details),
    path('books/create/', views.CreateBookView.as_view()),
    path('books/<int:id>/edit/', views.BookUpdateView.as_view()),
    path('books/<int:id>/delete/', views.delete_book),

    # Review URLs
    path('reviews/', views.ReviewListView.as_view()),
    path('reviews/<int:id>/', views.review_details),
    path('reviews/create/<int:book_id>/', views.create_review),
    path('reviews/<int:id>/edit/', views.ReviewUpdateView.as_view()),
    path('reviews/<int:id>/delete/', views.delete_review),

    # Sign Up
    path('sign-up/', views.SignUpView.as_view()),
]
