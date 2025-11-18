from django.urls import path
from . import views
app_name = 'dashboard'
urlpatterns = [
    path("home", views.dashboard_home, name="employee_dashboard"),  # main redirect target
    path("llm/", views.llm_chat_view, name="llm_chat"),
]
