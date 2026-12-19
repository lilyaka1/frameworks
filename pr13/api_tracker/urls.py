from django.contrib import admin
from django.urls import path

from integrations.views import (
    IntegrationDetailView,
    IntegrationListView,
    api_integrations,
    api_requests,
    dashboard,
    export_data,
    health,
)

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("integrations/cbv/", IntegrationListView.as_view(), name="integration_list_cbv"),
    path("integrations/cbv/<int:pk>/", IntegrationDetailView.as_view(), name="integration_detail_cbv"),
    path("export/", export_data, name="export_data"),
    path("api/integrations/", api_integrations, name="api_integrations"),
    path("api/requests/", api_requests, name="api_requests"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
