from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from django.http import HttpResponse
from django.shortcuts import render

from .models import ApiRequest, Service, User
from .services import (
    find_integrations,
    get_request_statistics,
    serialize_integrations,
    serialize_requests,
    sort_integrations,
)


def dashboard(request):
    query = request.GET.get("q", "")
    integrations = sort_integrations(find_integrations(query))
    context = {
        "services": Service.objects.prefetch_related("apis__keys"),
        "requests": ApiRequest.objects.select_related("api", "user").order_by("-created_at")[:20],
        "users": User.objects.order_by("username"),
        "integrations": integrations,
        "query": query,
        "statistics": get_request_statistics(),
    }
    return render(request, "dashboard.html", context)


def export_data(request):
    """Download integrations and API requests as a ZIP archive."""
    import json

    archive = BytesIO()
    with ZipFile(archive, "w", ZIP_DEFLATED) as zip_file:
        zip_file.writestr(
            "integrations.json",
            json.dumps(serialize_integrations(), ensure_ascii=False, indent=2) + "\n",
        )
        zip_file.writestr(
            "api_requests.json",
            json.dumps(serialize_requests(), ensure_ascii=False, indent=2) + "\n",
        )

    response = HttpResponse(archive.getvalue(), content_type="application/zip")
    response["Content-Disposition"] = 'attachment; filename="api_tracker_export.zip"'
    return response
