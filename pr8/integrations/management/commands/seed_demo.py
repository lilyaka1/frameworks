from django.core.management.base import BaseCommand

from integrations.models import Api, ApiKey, Integration, Service, User


class Command(BaseCommand):
    help = "Заполняет демонстрационной БД практической работы №8."

    def handle(self, *args, **options):
        user, _ = User.objects.update_or_create(
            username="monitor",
            defaults={"email": "monitor@example.com", "role": "operator"},
        )
        service, _ = Service.objects.update_or_create(
            name="Monitoring Demo",
            defaults={
                "url": "https://monitor.example.com",
                "description": "Демо-сервис для проверки healthcheck и логов.",
            },
        )
        api, _ = Api.objects.update_or_create(
            service=service,
            name="Monitoring API",
            defaults={"endpoint": "/health", "method": "GET", "version": "v1"},
        )
        ApiKey.objects.update_or_create(
            api=api,
            label="Monitoring",
            defaults={"value": "demo_monitor_key", "active": True},
        )
        Integration.objects.update_or_create(
            service=service,
            api_url="https://monitor.example.com/api/v1",
            defaults={"key_configured": True},
        )
        self.stdout.write(
            self.style.SUCCESS(
                "Демо-данные ПР8 добавлены для пользователя monitor."
            )
        )
