from django.db import models
from django.core.exceptions import ValidationError

from shared.enums.email import EmailTemplate
from .abstract_notification import AbstractNotification


def validate_email_template(value):
    try:
        if value not in [template.value for template in EmailTemplate]:
            raise ValidationError(f"{value} is not a valid email template name.")
    except Exception as e:
        raise ValidationError(f"Invalid email template: {e}")


class EmailNotification(AbstractNotification):

    subject = models.CharField("subject", max_length=255, help_text="Email subject line")
    template_name = models.CharField(
        "template name",
        max_length=255,
        choices=EmailTemplate.choices(),
        validators=[validate_email_template],
        help_text="Email template name",
    )
    context = models.JSONField(
        "context",
        default=dict,
        help_text="Context data for the email template",
    )
    to_recipients = models.JSONField(
        "to recipients",
        default=list,
        help_text="List of primary recipient email addresses",
    )

    cc_recipients = models.JSONField(
        "cc recipients",
        default=list,
        blank=True,
        help_text="List of CC recipient email addresses",
    )

    bcc_recipients = models.JSONField(
        "bcc recipients",
        default=list,
        blank=True,
        help_text="List of BCC recipient email addresses",
    )

    ses_message_id = models.CharField(
        "SES message ID",
        max_length=255,
        blank=True,
        help_text="SES message ID",
    )

    class Meta:
        verbose_name = "Email Notification"
        verbose_name_plural = "Email Notifications"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} - {len(self.to_recipients)} recipients"

    @property
    def all_recipients(self):
        return self.to_recipients + self.cc_recipients + self.bcc_recipients
