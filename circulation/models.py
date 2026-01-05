from django.db import models
from django.conf import settings
from catalog.models import BookCopy

User = settings.AUTH_USER_MODEL

class Loan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='loans')
    book_copy = models.OneToOneField(BookCopy, on_delete=models.CASCADE)
    issued_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField()
    returned_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user} → {self.book_copy}"
