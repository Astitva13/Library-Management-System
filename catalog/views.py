from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Q
from .models import Book, BookCopy
from .forms import BookForm
from circulation.views import is_librarian

@login_required
def book_list(request):
    books = Book.objects.annotate(
        total_copies=Count('copies'),
        available_copies=Count(
            'copies',
            filter=Q(copies__is_available=True)
        )
    )

    is_librarian = request.user.groups.filter(name="Librarian").exists()

    return render(request, 'catalog/book_list.html', {
        'books': books,
        'is_librarian': is_librarian,
    })



def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'catalog/book_detail.html', {'book': book})


@login_required
@user_passes_test(is_librarian)
def manage_copies(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    copies = book.copies.all()

    if request.method == "POST":
        BookCopy.objects.create(
            book=book,
            copy_number=copies.count() + 1
        )
        return redirect('manage_copies', book_id=book.id)

    return render(request, 'catalog/manage_copies.html', {
        'book': book,
        'copies': copies
    })


@login_required
@user_passes_test(is_librarian)
def delete_copy(request, copy_id):
    copy = get_object_or_404(BookCopy, id=copy_id, is_available=True)
    book_id = copy.book.id
    copy.delete()
    return redirect('manage_copies', book_id=book_id)


@login_required
@user_passes_test(is_librarian)
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'catalog/add_book.html', {'form': form})