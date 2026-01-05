from django.utils import timezone
from .models import Loan

def issue_book(user, book_copy, days=14):
    if not book_copy.is_available:
        raise ValueError("Book copy is not available")

    due_date = timezone.now() + timezone.timedelta(days=days)

    loan = Loan.objects.create(
        user=user,
        book_copy=book_copy,
        due_date=due_date
    )

    book_copy.is_available = False
    book_copy.save()

    return loan


def return_book(loan):
    if not loan.is_active:
        raise ValueError("Loan already closed")

    loan.returned_at = timezone.now()
    loan.is_active = False
    loan.save()

    book_copy = loan.book_copy
    book_copy.is_available = True
    book_copy.save()

    return loan
