from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Sum
from funds.models import FundContribution
from loans.models import LoanRequest


# ---------------- HOME ----------------
def home(request):
    # Total contributed money
    total_contributions = FundContribution.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0

    # Total approved loan amount
    total_disbursed = LoanRequest.objects.filter(
        status='APPROVED'
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    # Available fund
    available_fund = total_contributions - total_disbursed

    return render(request, 'home.html', {
        'total_contributions': total_contributions,
        'total_disbursed': total_disbursed,
        'available_fund': available_fund
    })


# ---------------- USER REGISTER ----------------
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(username=username, password=password)

        group, _ = Group.objects.get_or_create(name='normal_user')
        user.groups.add(group)

        return redirect('login')

    return render(request, 'register.html')


# ---------------- USER LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)

            if user.groups.filter(name='group_admin').exists():
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')

    return render(request, 'login.html')


# ---------------- ADMIN LOGIN ----------------
def admin_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user and user.groups.filter(name='group_admin').exists():
            login(request, user)
            return redirect('admin_dashboard')

        return render(request, 'admin_login.html', {
            'error': 'Invalid admin credentials'
        })

    return render(request, 'admin_login.html')


# ---------------- ADMIN REGISTER ----------------
def admin_register(request):
    if request.method == "POST":
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )

        group, _ = Group.objects.get_or_create(name='group_admin')
        user.groups.add(group)

        return redirect('admin_login')

    return render(request, 'admin_register.html')


# ---------------- MANAGE GROUPS (NEW FEATURE) ----------------
@login_required
def manage_groups(request):
    if not request.user.groups.filter(name='group_admin').exists():
        return HttpResponseForbidden("Access Denied")

    users = User.objects.all()
    groups = Group.objects.prefetch_related('user_set')

    # REMOVE USER FROM GROUP
    if request.method == "POST" and "remove_user" in request.POST:
        user_id = request.POST.get("user_id")
        group_id = request.POST.get("group_id")

        user = User.objects.get(id=user_id)
        group = Group.objects.get(id=group_id)
        user.groups.remove(group)

        return redirect('manage_groups')

    # CREATE / ASSIGN GROUP
    if request.method == "POST" and "create_group" in request.POST:
        group_name = request.POST.get("group_name")
        selected_users = request.POST.getlist("users")

        if group_name:
            group, created = Group.objects.get_or_create(name=group_name)

            for user_id in selected_users:
                user = User.objects.get(id=user_id)
                user.groups.add(group)

        return redirect('manage_groups')

    return render(request, "manage_groups.html", {
        "users": users,
        "groups": groups
    })

def logout_view(request):
    logout(request)
    return redirect('home')