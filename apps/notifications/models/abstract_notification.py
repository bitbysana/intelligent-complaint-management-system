from django.db import models
from django.conf import settings
from django.utils import timezone
from django.db.models.query import QuerySet
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

from ..utils import NotificationSeverity


class NotificationQuerySet(QuerySet):

    def not_delivered(self):
        return self.filter(delivered=False)

    def delivered(self):
        return self.filter(delivered=True)

    def unread(self, include_deleted=False):
        return self.filter(unread=True)

    def read(self, include_deleted=False):
        return self.filter(unread=False)

    def mark_all_as_read(self, notification_owner=None):
        qset = self.unread(True)
        if notification_owner:
            qset = qset.filter(notification_owner=notification_owner)

        return qset.update(unread=False)

    def mark_all_as_unread(self, notification_owner=None):
        qset = self.read(True)
        if notification_owner:
            qset = qset.filter(notification_owner=notification_owner)

        return qset.update(unread=True)

    def mark_as_not_delivered(self, notification_owner=None):
        qset = self.delivered()
        if notification_owner:
            qset = qset.filter(notification_owner=notification_owner)
        return qset.update(delivered=False)

    def mark_as_delivered(self, notification_owner=None):
        qset = self.not_delivered()
        if notification_owner:
            qset = qset.filter(notification_owner=notification_owner)
        return qset.update(delivered=True)


class AbstractNotification(models.Model):

    level = models.CharField(
        "level",
        choices=NotificationSeverity.choices(),
        default=NotificationSeverity.INFO.value,
        max_length=20,
    )

    notification_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="%(class)s",
        verbose_name="notification owner",
        blank=True,
        null=True,
    )

    actor_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name="%(class)s_actor",
        verbose_name="actor content type",
        blank=True,
        null=True,
    )
    actor_object_id = models.CharField("actor_object_id", max_length=255, blank=True, null=True)
    actor = GenericForeignKey("actor_content_type", "actor_object_id")
    actor.short_description = "actor"

    target_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name="%(class)s_target",
        verbose_name="target content type",
        blank=True,
        null=True,
    )
    target_object_id = models.CharField("target_object_id", max_length=255, blank=True, null=True)
    target = GenericForeignKey("target_content_type", "target_object_id")
    target.short_description = "target"

    action_object_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name="%(class)s_action_object",
        verbose_name="action object content type",
        blank=True,
        null=True,
    )
    action_object_id = models.CharField("action_object_id", max_length=255, blank=True, null=True)
    action_object = GenericForeignKey("action_object_content_type", "action_object_id")
    action_object.short_description = "action object"
    public = models.BooleanField("public", default=True)
    delivered = models.BooleanField("delivered", default=False)
    created_at = models.DateTimeField("created at", default=timezone.now)
    unread = models.BooleanField("unread", default=True, blank=False, db_index=True)

    objects = NotificationQuerySet.as_manager()

    class Meta:
        abstract = True
        ordering = ("-created_at",)
        indexes = [
            models.Index(fields=["notification_owner", "unread"]),
        ]
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"

    def timesince(self, now=None):
        from django.utils.timesince import timesince as timesince_

        return timesince_(self.created_at, now)

    def mark_as_read(self):
        if self.unread:
            self.unread = False
            self.save()

    def mark_as_delivered(self):
        if not self.delivered:
            self.delivered = True
            self.save()

    def mark_as_unread(self):
        if not self.unread:
            self.unread = True
            self.save()

    @property
    def actor_object_class(self) -> str:
        return self.actor_content_type.model_class().__name__

    @property
    def target_object_class(self) -> str:
        return self.target_content_type.model_class().__name__

    @property
    def action_object_class(self) -> str:
        return self.action_object_content_type.model_class().__name__
