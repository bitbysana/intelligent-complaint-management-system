import apps.notifications.models.email
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.CreateModel(
            name="EmailNotification",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "level",
                    models.CharField(
                        choices=[("info", "INFO"), ("warning", "WARNING"), ("error", "ERROR")],
                        default="info",
                        max_length=20,
                        verbose_name="level",
                    ),
                ),
                (
                    "actor_object_id",
                    models.CharField(
                        blank=True, max_length=255, null=True, verbose_name="actor_object_id"
                    ),
                ),
                (
                    "target_object_id",
                    models.CharField(
                        blank=True, max_length=255, null=True, verbose_name="target_object_id"
                    ),
                ),
                (
                    "action_object_id",
                    models.CharField(
                        blank=True, max_length=255, null=True, verbose_name="action_object_id"
                    ),
                ),
                ("public", models.BooleanField(default=True, verbose_name="public")),
                ("delivered", models.BooleanField(default=False, verbose_name="delivered")),
                (
                    "created_at",
                    models.DateTimeField(
                        default=django.utils.timezone.now, verbose_name="created at"
                    ),
                ),
                ("unread", models.BooleanField(db_index=True, default=True, verbose_name="unread")),
                (
                    "subject",
                    models.CharField(
                        help_text="Email subject line", max_length=255, verbose_name="subject"
                    ),
                ),
                (
                    "template_name",
                    models.CharField(
                        choices=[
                            ("listing_verification", "LISTING_VERIFICATION"),
                            ("BIDS_REVIEW", "BIDS_REVIEW"),
                            ("PASSWORD_RESET", "PASSWORD_RESET"),
                        ],
                        help_text="Email template name",
                        max_length=255,
                        validators=[apps.notifications.models.email.validate_email_template],
                        verbose_name="template name",
                    ),
                ),
                (
                    "context",
                    models.JSONField(
                        default=dict,
                        help_text="Context data for the email template",
                        verbose_name="context",
                    ),
                ),
                (
                    "to_recipients",
                    models.JSONField(
                        default=list,
                        help_text="List of primary recipient email addresses",
                        verbose_name="to recipients",
                    ),
                ),
                (
                    "cc_recipients",
                    models.JSONField(
                        blank=True,
                        default=list,
                        help_text="List of CC recipient email addresses",
                        verbose_name="cc recipients",
                    ),
                ),
                (
                    "bcc_recipients",
                    models.JSONField(
                        blank=True,
                        default=list,
                        help_text="List of BCC recipient email addresses",
                        verbose_name="bcc recipients",
                    ),
                ),
                (
                    "ses_message_id",
                    models.CharField(
                        blank=True,
                        help_text="SES message ID",
                        max_length=255,
                        verbose_name="SES message ID",
                    ),
                ),
                (
                    "action_object_content_type",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="%(class)s_action_object",
                        to="contenttypes.contenttype",
                        verbose_name="action object content type",
                    ),
                ),
                (
                    "actor_content_type",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="%(class)s_actor",
                        to="contenttypes.contenttype",
                        verbose_name="actor content type",
                    ),
                ),
                (
                    "notification_owner",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="%(class)s",
                        to=settings.AUTH_USER_MODEL,
                        verbose_name="notification owner",
                    ),
                ),
                (
                    "target_content_type",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="%(class)s_target",
                        to="contenttypes.contenttype",
                        verbose_name="target content type",
                    ),
                ),
            ],
            options={
                "verbose_name": "Email Notification",
                "verbose_name_plural": "Email Notifications",
                "ordering": ["-created_at"],
            },
        ),
    ]
