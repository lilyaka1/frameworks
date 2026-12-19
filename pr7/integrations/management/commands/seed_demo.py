from django.core.management.base import BaseCommand

from integrations.models import Api, ApiKey, Integration, Service, User


class Command(BaseCommand):
    help = "Заполняет демонстрационной БД практической работы №7."

    def handle(self, *args, **options):
        user, _ = User.objects.update_or_create(
            username="demo",
            defaults={"email": "demo@example.com", "role": "viewer"},
        )
        service, _ = Service.objects.update_or_create(
            name="Docker Demo",
            defaults={
                "url": "https://docker-demo.example.com",
                "description": "Демо-сервис для проверки деплоя.",
            },
        )
        api, _ = Api.objects.update_or_create(
            service=service,
            name="Deployment API",
            defaults={"endpoint": "/health", "method": "GET", "version": "v1"},
        )
        ApiKey.objects.update_or_create(
            api=api,
            label="Deployment",
            defaults={"value": "demo_deploy_key", "active": True},
        )
        Integration.objects.update_or_create(
            service=service,
            api_url="https://docker-demo.example.com/api/v1",
            defaults={"key_configured": True},
        )
        self.stdout.write(
            self.style.SUCCESS(
                "Демо-данные ПР7 добавлены для пользователя demo."
            )
        )
