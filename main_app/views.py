
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Review
from .forms import BookForm, ReviewForm

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required


# First parameter of function views is always request
def homepage(request) -> HttpResponse:
    return render(request, 'homepage.html')


# BOOK VIEWS

@login_required
def all_books(request):
    books = Book.objects.filter(user=request.user)
    return render(request, 'book_list.html', {'books': books})


@login_required
def book_details(request, id):
    book = get_object_or_404(Book, id=id, user=request.user)
    return render(request, 'book_details.html', {'book': book})


# Full CRUD

@login_required
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            return redirect('/books')

    form = BookForm()
    return render(request, 'book_form.html', {'form': form})


@login_required
def update_book(request, id):
    book = get_object_or_404(Book, id=id, user=request.user)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            book = form.save()
            return redirect('/books')

    form = BookForm(instance=book)
    return render(request, 'book_form.html', {'form': form})


@login_required
def delete_book(request, id):
    book = get_object_or_404(Book, id=id, user=request.user)
    book.delete()
    return redirect('/books')


from django.views.generic import CreateView, ListView, UpdateView


class CreateBookView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = '/books'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)


class BookUpdateView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = '/books'
    pk_url_kwarg = 'id'

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)


# REVIEW VIEWS

@login_required
def all_reviews(request):
    reviews = Review.objects.filter(book__user=request.user)
    return render(request, 'review_list.html', {'reviews': reviews})


@login_required
def review_details(request, id):
    review = get_object_or_404(Review, id=id, book__user=request.user)
    return render(request, 'review_details.html', {'review': review})


@login_required
def create_review(request, book_id):
    book = get_object_or_404(Book, id=book_id, user=request.user)

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.save()
            return redirect('/reviews')

    form = ReviewForm()
    return render(request, 'review_form.html', {'form': form})


@login_required
def update_review(request, id):
    review = get_object_or_404(Review, id=id, book__user=request.user)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():
            review = form.save()
            return redirect('/reviews')

    form = ReviewForm(instance=review)
    return render(request, 'review_form.html', {'form': form})


@login_required
def delete_review(request, id):
    review = get_object_or_404(Review, id=id, book__user=request.user)
    review.delete()
    return redirect('/reviews')


class CreateReviewView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'review_form.html'
    success_url = '/reviews'

    def form_valid(self, form):
        book = get_object_or_404(
            Book,
            id=self.kwargs['book_id'],
            user=self.request.user
        )
        form.instance.book = book
        return super().form_valid(form)


class ReviewListView(LoginRequiredMixin, ListView):
    model = Review
    template_name = 'review_list.html'
    context_object_name = 'reviews'

    def get_queryset(self):
        return Review.objects.filter(book__user=self.request.user)


class ReviewUpdateView(LoginRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'review_form.html'
    success_url = '/reviews'
    pk_url_kwarg = 'id'

    def get_queryset(self):
        return Review.objects.filter(book__user=self.request.user)


# SIGN UP

from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = '/auth/login'
