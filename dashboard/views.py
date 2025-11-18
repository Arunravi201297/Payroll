from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Menu  # your dashboard menu app
from employees.models import Employee  # your custom user/employee model
from .llm_service import get_llm_response

@login_required
def dashboard_home(request):
    company = request.user.company  # employee's company

    # Fetch menus for this company
    menus = Menu.objects.filter(company=company, is_active=True).order_by('order')

    return render(request, 'dashboard/dashboard.html', {
        'company': company,
        'menus': menus,
        'title': 'Dashboard'
    })

def llm_chat_view(request):
    response = None
    user_input = None

    if request.method == "POST":
        user_input = request.POST.get("prompt")
        response = get_llm_response(user_input)

    return render(request, "dashboard/llm.html", {
        "response": response,
        "user_input": user_input
    })
