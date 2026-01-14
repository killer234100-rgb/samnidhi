from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import LoanRequest
from django.db.models import Count
from django.utils import timezone
from funds.models import FundContribution
@login_required
def user_dashboard(request):
    loans = LoanRequest.objects.filter(user=request.user).order_by('-requested_at')
    user_groups = request.user.groups.all()   # 👈 ADD THIS
    funds_contributed = FundContribution.objects.filter(user=request.user)


    return render(request, 'user_dashboard.html', {
        'loans': loans,
        'user_groups': user_groups,
        'funds_contributed': funds_contributed
    })
@login_required
def request_loan(request):
    if request.method == "POST":
        amount = request.POST.get('amount')
        purpose = request.POST.get('purpose')
        interest_rate = request.POST.get('interest_rate')
        duration_months = request.POST.get('duration_months')

        # SAFETY CHECK (IMPORTANT)
        if not interest_rate or not duration_months:
            return render(request, 'request_loan.html', {
                'error': 'Please fill all required fields'
            })

        LoanRequest.objects.create(
            user=request.user,
            amount=amount,
            purpose=purpose,
            interest_rate=float(interest_rate),
            duration_months=int(duration_months)
        )

        return redirect('user_dashboard')

    return render(request, 'request_loan.html')

@login_required
def admin_dashboard(request):
    if not request.user.groups.filter(name='group_admin').exists():
        return HttpResponseForbidden("Access Denied")

    loans = LoanRequest.objects.all().order_by('-requested_at')
    return render(request, 'admin_dashboard.html', {'loans': loans})


@login_required
def approve_loan(request, loan_id):
    if not request.user.groups.filter(name='group_admin').exists():
        return HttpResponseForbidden("Access Denied")

    loan = LoanRequest.objects.get(id=loan_id)

    loan.status = 'APPROVED'
    loan.approved_at = timezone.now()
    loan.save()

    return redirect('admin_dashboard')

def admin_analytics(request):
    if not request.user.groups.filter(name='group_admin').exists():
        return HttpResponseForbidden("Access Denied")

    status_data = LoanRequest.objects.values('status').annotate(count=Count('id'))

    context = {
        'status_data': list(status_data),
        'total_loans': LoanRequest.objects.count(),
        'approved_loans': LoanRequest.objects.filter(status='APPROVED').count(),
        'rejected_loans': LoanRequest.objects.filter(status='REJECTED').count(),
    }

    return render(request, 'admin_analytics.html', context)

def reject_loan(request, loan_id):
    loan = LoanRequest.objects.get(id=loan_id)

    if request.method == "POST":
        print("POST DATA:", request.POST)   # 👈 DEBUG LINE

        loan.status = "REJECTED"
        loan.reject_reason = request.POST.get("reason")
        loan.save()

        # Reload from database
        loan.refresh_from_db()
        print("SAVED REASON:", loan.reject_reason)   # 👈 DEBUG LINE

        return redirect("admin_dashboard")

    return render(request, "reject_loan.html", {"loan": loan})
