from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from catalog.models import BookCopy
from .services import issue_book, return_book
from .models import Loan
from .forms import IssueBookForm

def is_librarian(user):
    return user.groups.filter(name="Librarian").exists()


@login_required
@user_passes_test(is_librarian)
def issue_book_view(request):
    if request.method == "POST":
        form = IssueBookForm(request.POST)
        if form.is_valid():
            issue_book(
                user=form.cleaned_data['user'],
                book_copy=form.cleaned_data['book_copy']
            )
            return redirect('active_loans')
    else:
        form = IssueBookForm()

    return render(request, 'circulation/issue_book.html', {
        'form': form
    })

@login_required
@user_passes_test(is_librarian)
def return_book_view(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    return_book(loan)
    return redirect('dashboard')


@login_required
@user_passes_test(is_librarian)
def active_loans(request):
    loans = Loan.objects.filter(is_active=True).select_related(
        'user', 'book_copy', 'book_copy__book'
    )

    return render(request, 'circulation/active_loans.html', {
        'loans': loans
    })