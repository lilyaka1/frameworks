from django.core.management.base import BaseCommand

from integrations.models import (
    Api,
    ApiKey,
    ApiRequest,
    Integration,
    Service,
    User,
)


class Command(BaseCommand):
    help = "Заполняет базу демонстрационными данными практической работы №6."

    def handle(self, *args, **options):
        users = {}
        for username, email, role in (
            ("admin", "admin@example.com", "administrator"),
            ("analyst", "analyst@example.com", "analyst"),
            ("developer", "developer@example.com", "developer"),
        ):
            users[username], _ = User.objects.update_or_create(
                username=username,
                defaults={"email": email, "role": role},
            )

        catalog = {}
        for service_name, url, api_name, endpoint, method, version in (
            (
                "Погода",
                "https://weather.example.com",
                "Weather API",
                "/forecast",
                "GET",
                "v1",
            ),
            (
                "Курсы валют",
                "https://currency.example.com",
                "Currency API",
                "/rates",
                "GET",
                "v2",
            ),
            (
                "Доставка",
                "https://delivery.example.com",
                "Delivery API",
                "/shipments",
                "POST",
                "v1",
            ),
        ):
            service, _ = Service.objects.update_or_create(
                name=service_name,
                defaults={
                    "url": url,
                    "description": f"Демонстрационный сервис {service_name}.",
                },
            )
            api, _ = Api.objects.update_or_create(
                service=service,
                name=api_name,
                defaults={
                    "endpoint": endpoint,
                    "method": method,
                    "version": version,
                },
            )
            ApiKey.objects.update_or_create(
                api=api,
                label="Основной",
                defaults={
                    "value": f"demo_{api_name.lower().replace(' ', '_')}",
                    "active": True,
                },
            )
            catalog[service_name] = (service, api)

        integrations = {}
        for service_name, (service, api) in catalog.items():
            integration, _ = Integration.objects.update_or_create(
                service=service,
                api_url=f"{service.url}/api/{api.version}",
                defaults={"key_configured": True},
            )
            integrations[service_name] = integration

        for service_name, username, status_code, duration_ms in (
            ("Погода", "admin", 200, 142.5),
            ("Погода", "developer", 503, 812.0),
            ("Курсы валют", "analyst", 200, 97.3),
            ("Доставка", "developer", 201, 234.8),
        ):
            service, api = catalog[service_name]
            ApiRequest.objects.update_or_create(
                integration=integrations[service_name],
                user=users[username],
                endpoint=api.endpoint,
                defaults={
                    "api": api,
                    "method": api.method,
                    "status_code": status_code,
                    "duration_ms": duration_ms,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Демонстрационные данные практической работы №6 добавлены."
            )
        )
