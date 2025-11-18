from django.contrib.auth.models import AbstractUser
from django.db import models
from companies.models import Company

class Employee(AbstractUser):
    ROLE_CHOICES = (
        ('superadmin', 'Super Admin'),
        ('companyadmin', 'Company Admin'),
        ('employee', 'Employee'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True)
    emp_code = models.CharField(max_length=10, unique=True, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)
    designation = models.CharField(max_length=100, null=True, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    date_of_joining = models.DateField(null=True, blank=True)
    is_active_employee = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
