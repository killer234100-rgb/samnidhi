from django.db import models
from django.contrib.auth.models import User

class LoanRequest(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()
    purpose = models.TextField()

    interest_rate = models.FloatField(default=12.0)  # % per year
    duration_months = models.PositiveIntegerField(default=12)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')

    requested_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.TextField(null=True, blank=True)

    def emi(self):
        """EMI formula"""
        r = self.interest_rate / (12 * 100)
        n = self.duration_months
        p = self.amount
        return round((p * r * (1 + r) ** n) / ((1 + r) ** n - 1), 2)

    def __str__(self):
        return f"{self.user.username} - ₹{self.amount}"
