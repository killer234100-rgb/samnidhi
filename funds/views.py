from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import FundContribution


@login_required
def contribute_fund(request):
    if request.method == "POST":
        amount = request.POST.get("amount")

        if amount:
            FundContribution.objects.create(
                user=request.user,
                amount=float(amount)
            )

        return redirect('user_dashboard')

    return render(request, 'contribute_fund.html')
