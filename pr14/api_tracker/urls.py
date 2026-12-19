from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from integrations.views import api_integrations, api_requests, dashboard, export_data, health

urlpatterns = [
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("", dashboard, name="dashboard"),
    path("export/", export_data, name="export_data"),
    path("api/integrations/", api_integrations, name="api_integrations"),
    path("api/requests/", api_requests, name="api_requests"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
