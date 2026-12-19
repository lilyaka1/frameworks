from django.contrib import admin

from .models import Api, ApiKey, ApiRequest, Integration, Service, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "role")
    list_filter = ("role",)
    search_fields = ("username", "email")
    ordering = ("username",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "url")
    search_fields = ("name", "url", "description")
    ordering = ("name",)


@admin.register(Integration)
class IntegrationAdmin(admin.ModelAdmin):
    list_display = ("service", "api_url", "key_configured")
    list_filter = ("key_configured", "service")
    search_fields = ("service__name", "api_url")
    actions = ("mark_key_configured",)

    @admin.action(description="Отметить ключ как настроенный")
    def mark_key_configured(self, request, queryset):
        updated = queryset.update(key_configured=True)
        self.message_user(request, f"Обновлено интеграций: {updated}")


@admin.register(Api)
class ApiAdmin(admin.ModelAdmin):
    list_display = ("name", "service", "method", "version", "endpoint")
    list_filter = ("method", "version", "service")
    search_fields = ("name", "endpoint", "service__name")


@admin.register(ApiKey)
class ApiKeyAdmin(admin.ModelAdmin):
    list_display = ("label", "api", "active", "expires_at")
    list_filter = ("active",)
    search_fields = ("label", "api__name")


@admin.register(ApiRequest)
class ApiRequestAdmin(admin.ModelAdmin):
    list_display = ("method", "endpoint", "status_code", "user", "created_at")
    list_filter = ("method", "status_code", "created_at")
    search_fields = ("endpoint", "user__username", "api__name")
    date_hierarchy = "created_at"
