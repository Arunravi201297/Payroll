from django.db import models
from companies.models import Company  # assuming you already have a Company model
from django.contrib.auth.models import User
# from .models import Menu  # your dashboard menu app


class Menu(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='menus')
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True, null=True)
    url = models.CharField(max_length=200, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.company.name} - {self.name}"


class SubMenu(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='submenus')
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='submenus')
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.company.name} - {self.menu.name} → {self.name}"
