from django.core.management.base import BaseCommand

from integrations.models import Api, ApiKey, Integration, Service, User


class Command(BaseCommand):
    help = "Заполняет демонстрационной БД практической работы №9."

    def handle(self, *args, **options):
        user, _ = User.objects.update_or_create(
            username="requirements",
            defaults={"email": "requirements@example.com", "role": "analyst"},
        )
        service, _ = Service.objects.update_or_create(
            name="Requirements Demo",
            defaults={
                "url": "https://requirements.example.com",
                "description": (
                    "Демо-сервис для проверки требований "
                    "монолитного приложения."
                ),
            },
        )
        api, _ = Api.objects.update_or_create(
            service=service,
            name="Requirements API",
            defaults={
                "endpoint": "/requirements",
                "method": "GET",
                "version": "v1",
            },
        )
        ApiKey.objects.update_or_create(
            api=api,
            label="Requirements",
            defaults={"value": "demo_requirements_key", "active": True},
        )
        Integration.objects.update_or_create(
            service=service,
            api_url="https://requirements.example.com/api/v1",
            defaults={"key_configured": True},
        )
        self.stdout.write(
            self.style.SUCCESS(
                "Демо-данные ПР9 добавлены для пользователя requirements."
            )
        )
