import apps.notifications.models.email
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("notifications", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="emailnotification",
            name="template_name",
            field=models.CharField(
                choices=[("PASSWORD_RESET", "PASSWORD_RESET")],
                help_text="Email template name",
                max_length=255,
                validators=[apps.notifications.models.email.validate_email_template],
                verbose_name="template name",
            ),
        ),
    ]
