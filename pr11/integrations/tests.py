import json

from django.contrib.auth.models import User as DjangoUser
from django.test import TestCase

from .models import Api, Integration, Service, User


class IntegrationApiTests(TestCase):
    def setUp(self):
        self.service = Service.objects.create(name="Weather", url="https://weather.example")
        Integration.objects.create(service=self.service, api_url="https://weather.example/v1")
        self.api = Api.objects.create(service=self.service, name="Weather API", endpoint="/health")
        self.user = User.objects.create(username="operator", email="operator@example.com")

    def test_public_api_is_cached_shape(self):
        response = self.client.get("/api/integrations/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["integrations"][0]["service"], "Weather")

    def test_request_api_requires_authentication(self):
        response = self.client.post("/api/requests/", data="{}", content_type="application/json")
        self.assertEqual(response.status_code, 302)

    def test_authenticated_request_validates_and_creates_record(self):
        DjangoUser.objects.create_user(username="admin", password="safe-password")
        self.client.login(username="admin", password="safe-password")
        response = self.client.post(
            "/api/requests/",
            data=json.dumps({"api_id": self.api.id, "user_id": self.user.id, "status_code": 200}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)


class IntegrationFormTests(TestCase):
    def setUp(self):
        self.django_user = DjangoUser.objects.create_user(
            username="admin",
            password="safe-password",
        )
        self.client.login(username="admin", password="safe-password")
        self.service = Service.objects.create(
            name="Weather",
            url="https://weather.example",
        )

    def test_create_integration_form(self):
        response = self.client.post("/integrations/new/", {
            "service": self.service.pk,
            "api_url": "https://weather.example/v1",
            "key_configured": "on",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Integration.objects.filter(api_url="https://weather.example/v1").exists())

    def test_edit_integration_form(self):
        integration = Integration.objects.create(
            service=self.service,
            api_url="https://weather.example/old",
        )
        response = self.client.post(f"/integrations/{integration.pk}/edit/", {
            "service": self.service.pk,
            "api_url": "https://weather.example/new",
        })
        self.assertEqual(response.status_code, 302)
        integration.refresh_from_db()
        self.assertEqual(integration.api_url, "https://weather.example/new")

    def test_delete_integration_requires_post(self):
        integration = Integration.objects.create(
            service=self.service,
            api_url="https://weather.example/delete",
        )
        get_response = self.client.get(f"/integrations/{integration.pk}/delete/")
        post_response = self.client.post(f"/integrations/{integration.pk}/delete/")
        self.assertEqual(get_response.status_code, 405)
        self.assertEqual(post_response.status_code, 302)
        self.assertFalse(Integration.objects.filter(pk=integration.pk).exists())
