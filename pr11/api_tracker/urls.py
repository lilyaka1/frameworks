from django.contrib import admin
from django.urls import path

from integrations.views import (
    api_integrations,
    api_requests,
    dashboard,
    export_data,
    health,
    integration_create,
    integration_delete,
    integration_edit,
)

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("integrations/new/", integration_create, name="integration_create"),
    path("integrations/<int:pk>/edit/", integration_edit, name="integration_edit"),
    path("integrations/<int:pk>/delete/", integration_delete, name="integration_delete"),
    path("export/", export_data, name="export_data"),
    path("api/integrations/", api_integrations, name="api_integrations"),
    path("api/requests/", api_requests, name="api_requests"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
