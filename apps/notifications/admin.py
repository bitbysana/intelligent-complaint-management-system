from django.contrib import admin

from .models import EmailNotification


class AbstractNotificationAdmin(admin.ModelAdmin):
    list_display = (
        "notification_owner",
        "actor",
        "target",
        "level",
        "unread",
        "public",
    )
    list_filter = (
        "level",
        "unread",
        "public",
        "created_at",
    )

    def get_queryset(self, request):
        qs = super(AbstractNotificationAdmin, self).get_queryset(request)
        return qs.prefetch_related("actor")


admin.site.register(EmailNotification, AbstractNotificationAdmin)
