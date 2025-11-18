from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register, name="register"),
    path(
        "superadmin/dashboard/", views.superadmin_dashboard, name="superadmin_dashboard"
    ),
    path("company/dashboard/", views.company_dashboard, name="company_dashboard"),
    path("employee/dashboard/", views.employee_dashboard, name="employee_dashboard"),
    path("export/excel/", views.export_employees_excel, name="export_excel"),
    path("logout/", views.logout_view, name="logout"),
]
