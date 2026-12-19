from django.contrib import admin
from django.urls import path
from integrations.views import dashboard, export_data

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("export/", export_data, name="export_data"),
    path("admin/", admin.site.urls),
]
