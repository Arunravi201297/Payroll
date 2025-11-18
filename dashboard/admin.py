from django.contrib import admin
from .models import Menu, SubMenu


class SubMenuInline(admin.TabularInline):
    model = SubMenu
    extra = 1


class MenuAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'order', 'is_active')
    list_filter = ('company',)
    inlines = [SubMenuInline]


admin.site.register(Menu, MenuAdmin)
admin.site.register(SubMenu)
