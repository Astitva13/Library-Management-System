from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_redirect(request):
    user = request.user

    if user.groups.filter(name='Admin').exists():
        return redirect('admin_dashboard')
    elif user.groups.filter(name='Librarian').exists():
        return redirect('librarian_dashboard')
    else:
        return redirect('user_dashboard')
    

def user_dashboard(request):
    return render(request, 'dashboard/user_dashboard.html')

def librarian_dashboard(request):
    return render(request, 'dashboard/librarian_dashboard.html')

def admin_dashboard(request):
    return render(request, 'dashboard/admin_dashboard.html')