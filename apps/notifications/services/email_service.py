import logging
from django.conf import settings
from django.utils.html import strip_tags
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

from ..models import EmailNotification
from shared.enums import EmailTemplate
from ..utils import get_subject_and_template_name

logger = logging.getLogger(__name__)


class EmailNotificationService:

    @staticmethod
    def create_email_notification(
        subject,
        template_name,
        context_data,
        to_recipients,
        cc_recipients=None,
        bcc_recipients=None,
        notification_owner=None,
        actor=None,
        target=None,
        action_object=None,
        level=None,
    ):
        notification_kwargs = {
            "notification_owner": notification_owner,
            "subject": subject,
            "template_name": template_name,
            "context": context_data,
            "to_recipients": to_recipients,
            "cc_recipients": cc_recipients or [],
            "bcc_recipients": bcc_recipients or [],
            "actor": actor,
            "target": target,
            "action_object": action_object,
        }

        if level is not None:
            notification_kwargs["level"] = level

        return EmailNotification.objects.create(**notification_kwargs)

    @staticmethod
    def send_email(
        template_name: EmailTemplate,
        recipient_emails: list[str],
        context_data: dict,
        file_data=None,
        cc_recipients=None,
        bcc_recipients=None,
    ):
        subject, template_path = get_subject_and_template_name(template_name, context_data)
        email_notification = EmailNotificationService.create_email_notification(
            subject=subject,
            template_name=template_name.value,
            context_data=context_data,
            to_recipients=recipient_emails,
            cc_recipients=cc_recipients or [],
            bcc_recipients=bcc_recipients or [],
        )

        email_data = {
            "subject": subject,
            "template": template_path,
            "context": context_data,
            "to_recipients": recipient_emails,
            "cc_recipients": cc_recipients,
            "bcc_recipients": bcc_recipients,
            "file_data": file_data,
            "email_notification_id": email_notification.id,
        }

        try:
            EmailNotificationService._send_email_task(**email_data)
            email_notification.mark_as_delivered()
            logger.info(
                f"Email sent to {len(recipient_emails)} recipients, "
                f"CC: {len(cc_recipients or [])} recipients, "
                f"BCC: {len(bcc_recipients or [])} recipients"
            )
        except Exception as e:
            logger.error(f"Failed to send email: {str(e)}")
            raise

    @staticmethod
    def _send_email_task(
        template: str,
        to_recipients: list[str],
        context: dict[str, any],
        subject: str,
        email_notification_id: int,
        file_data: dict[str, any] = None,
        cc_recipients: list[str] = None,
        bcc_recipients: list[str] = None,
    ) -> bool:
        try:
            logger.info(
                f"Sending email to {to_recipients} with notification ID {email_notification_id}"
            )

            html_content = render_to_string(f"{template}", context)
            text_content = strip_tags(html_content)

            email = EmailMultiAlternatives(
                subject=subject,
                body=text_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=to_recipients,
                cc=cc_recipients,
                bcc=bcc_recipients,
                headers={"Notification-ID": str(email_notification_id)},
            )

            email.attach_alternative(html_content, "text/html")

            if file_data:
                email.attach(
                    file_data["file_name"],
                    file_data["file_content"],
                    file_data["mime_type"],
                )

            email.send()

        except Exception as exc:
            logger.error("Failed to send email to %s: %s", to_recipients, str(exc), exc_info=True)
            raise exc
