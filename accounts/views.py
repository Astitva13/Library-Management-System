from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import Group
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import UserRegisterForm, AdminUserCreateForm
from .models import User



def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            user_group = Group.objects.get(name='User')
            user.groups.add(user_group)

            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
        
    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')


def is_admin(user):
    return user.groups.filter(name="Admin").exists()


@login_required
@user_passes_test(is_admin)
def admin_user_list(request):
    users = User.objects.exclude(groups__name="Admin")
    return render(request, 'accounts/admin_user_list.html', {
        'users': users
    })


@login_required
@user_passes_test(is_admin)
def admin_create_user(request):
    if request.method == "POST":
        form = AdminUserCreateForm(request.POST)
        if form.is_valid():
            user = form.save()
            role_name = form.cleaned_data['role']

            role_group = Group.objects.get(name=role_name)
            user.groups.add(role_group)

            if role_name == "Librarian":
                user.is_staff = True
                user.save()

            return redirect('admin_user_list')
    else:
        form = AdminUserCreateForm()

    return render(request, 'accounts/admin_user_form.html', {
        'form': form,
        'title': 'Create User'
    })


@login_required
@user_passes_test(is_admin)
def admin_edit_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        role = request.POST.get("role")
        user.groups.clear()
        user.groups.add(Group.objects.get(name=role))
        user.save()

        return redirect('admin_user_list')

    return render(request, 'accounts/admin_user_edit.html', {
        'user_obj': user,
        'roles': ['User', 'Librarian']
    })
