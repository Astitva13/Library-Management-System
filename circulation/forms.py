from django import forms
from catalog.models import BookCopy
from accounts.models import User

class IssueBookForm(forms.Form):
    user = forms.ModelChoiceField(queryset=User.objects.all())
    book_copy = forms.ModelChoiceField(
        queryset=BookCopy.objects.filter(is_available=True)
    )
