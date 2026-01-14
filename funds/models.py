from django.db import models
from django.contrib.auth.models import User


class FundContribution(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.FloatField()
    contributed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → ₹{self.amount}"
