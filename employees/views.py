import pandas as pd
from django.shortcuts import render, redirect
from .forms import LoginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from companies.models import Company
from .models import Employee
from .forms import UserRegisterForm
import openpyxl
from django.http import HttpResponse
from io import BytesIO # Used to hold the Excel file in memory


def login_view(request):
    # form = LoginForm(request.POST or None)  # always create form

    error = None
    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if hasattr(user, "role"):
                if user.role == "superadmin":
                    return redirect("superadmin_dashboard")
                elif user.role == "companyadmin":
                    return redirect("company_dashboard")
                else:
                    return redirect("employee_dashboard")
            else:
                return redirect("employee_dashboard")
        else:
            error = "Invalid credentials"

    # Always pass form to template, even for GET request
    return render(request, "employees/login.html", {"error": error})


@login_required
def superadmin_dashboard(request):
    companies = Company.objects.all()
    return render(
        request, "employees/superadmin_dashboard.html", {"companies": companies}
    )


@login_required
def company_dashboard(request):
    company = request.user.company
    employees = Employee.objects.filter(company=company)
    return render(
        request,
        "employees/company_dashboard.html",
        {"company": company, "employees": employees},
    )


def employee_dashboard(request):
    company = request.user.company
    menus = (
        company.menu_set.filter(is_active=True).order_by("order")
        if hasattr(company, "menu_set")
        else []
    )
    return render(
        request,
        "employees/employee_dashboard.html",
        {"company": company, "menus": menus, "title": "Employee Dashboard"},
    )


def export_employees_excel_pandas(request):
    # 1. Fetch data from the database
    # Select related fields for efficiency and clarity
    employees_queryset = Employee.objects.select_related("company").all()

    # 2. Prepare data for the DataFrame
    data_list = []
    for emp in employees_queryset:
        data_list.append(
            {
                "ID": emp.id,
                "Username": emp.username,
                "Email": emp.email,
                "Role": emp.role,
                "Company": emp.company.name if emp.company else "",
                "Department": emp.department,
                "Designation": emp.designation,
                "Salary": emp.salary,
            }
        )

    # 3. Create a Pandas DataFrame
    df = pd.DataFrame(data_list)

    # 4. Write DataFrame to an Excel file in memory (BytesIO)
    output = BytesIO()

    # Use the Pandas Excel writer, specifying the sheet name
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer, sheet_name="Employees", index=False
        )  # index=False prevents writing the DataFrame index

    # Move the cursor to the beginning of the stream
    output.seek(0)

    # 5. Prepare the HTTP Response
    response = HttpResponse(
        output.read(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = 'attachment; filename="employees.xlsx"'

    return response


def logout_view(request):
    logout(request)
    return redirect("login")


def register(request):
    form = UserRegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account created successfully! You can now login.")
        return redirect("login")
    return render(request, "employees/register.html", {"form": form})
