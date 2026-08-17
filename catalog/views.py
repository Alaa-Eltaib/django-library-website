from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect

from .models import Book, Category
from .forms import ContactForm


def home(request):
    featured_books = Book.objects.filter(is_featured=True).select_related('category')[:6]
    if not featured_books:
        # Fall back to the most recently added books if nothing is marked featured.
        featured_books = Book.objects.select_related('category').order_by('-created_at')[:6]
    categories = Category.objects.all()
    context = {
        'featured_books': featured_books,
        'categories': categories,
    }
    return render(request, 'catalog/home.html', context)


def book_list(request):
    books = Book.objects.select_related('category').all()
    categories = Category.objects.all()

    selected_slug = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()

    if selected_slug:
        books = books.filter(category__slug=selected_slug)

    if query:
        books = books.filter(title__icontains=query)

    context = {
        'books': books,
        'categories': categories,
        'selected_slug': selected_slug,
        'query': query,
    }
    return render(request, 'catalog/book_list.html', context)


def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related('category'), pk=pk)
    related_books = Book.objects.filter(category=book.category).exclude(pk=book.pk)[:4]
    context = {
        'book': book,
        'related_books': related_books,
    }
    return render(request, 'catalog/book_detail.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks for reaching out! We will get back to you soon.')
            return redirect('catalog:contact')
    else:
        form = ContactForm()

    return render(request, 'catalog/contact.html', {'form': form})
