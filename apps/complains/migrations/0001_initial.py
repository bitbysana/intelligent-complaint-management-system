from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Complain",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "complain_id",
                    models.CharField(blank=True, max_length=50, null=True, unique=True),
                ),
                ("post_id", models.CharField(blank=True, max_length=50, null=True, unique=True)),
                ("response_at", models.DateTimeField(auto_now=True)),
                (
                    "response_picture",
                    models.ImageField(blank=True, null=True, upload_to="complains/responses/"),
                ),
                ("response_title", models.CharField(blank=True, max_length=255, null=True)),
                ("agree_to_response", models.BooleanField(default=False)),
                ("is_complain", models.BooleanField(default=False)),
                ("country", models.CharField(choices=[("pakistan", "Pakistan")], max_length=100)),
                (
                    "division",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("karachi", "Karachi")], max_length=100
                    ),
                ),
                (
                    "province",
                    models.CharField(
                        choices=[("punjab", "Punjab"), ("sindh", "Sindh")], max_length=100
                    ),
                ),
                (
                    "district",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("faisalabad", "Faisalabad")], max_length=100
                    ),
                ),
                ("address", models.TextField()),
                (
                    "complain_type",
                    models.CharField(
                        choices=[
                            ("electricity_issue", "Electricity Issue"),
                            ("water_issue", "Water Issue"),
                        ],
                        max_length=200,
                    ),
                ),
                (
                    "priority",
                    models.CharField(
                        choices=[("low", "Low"), ("medium", "Medium"), ("high", "High")],
                        max_length=20,
                    ),
                ),
                ("complain_title", models.CharField(max_length=255)),
                ("complain_description", models.TextField()),
                (
                    "complain_image",
                    models.ImageField(blank=True, null=True, upload_to="complains/images/"),
                ),
            ],
        ),
        migrations.CreateModel(
            name="DistrictLevel",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("country", models.CharField(choices=[("pakistan", "Pakistan")], max_length=100)),
                (
                    "division",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("karachi", "Karachi")], max_length=100
                    ),
                ),
                (
                    "province",
                    models.CharField(
                        choices=[("punjab", "Punjab"), ("sindh", "Sindh")], max_length=100
                    ),
                ),
                (
                    "district",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("faisalabad", "Faisalabad")], max_length=100
                    ),
                ),
                (
                    "head_rank",
                    models.CharField(
                        choices=[
                            ("senior_officer", "Senior Officer"),
                            ("manager", "Manager"),
                            ("head", "Head"),
                        ],
                        max_length=50,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name="ProvencialLevel",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("country", models.CharField(choices=[("pakistan", "Pakistan")], max_length=100)),
                (
                    "division",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("karachi", "Karachi")], max_length=100
                    ),
                ),
                (
                    "province",
                    models.CharField(
                        choices=[("punjab", "Punjab"), ("sindh", "Sindh")], max_length=100
                    ),
                ),
                (
                    "head_rank",
                    models.CharField(
                        choices=[
                            ("senior_officer", "Senior Officer"),
                            ("manager", "Manager"),
                            ("head", "Head"),
                        ],
                        max_length=50,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name="RelevantDepartment",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("country", models.CharField(choices=[("pakistan", "Pakistan")], max_length=100)),
                (
                    "division",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("karachi", "Karachi")], max_length=100
                    ),
                ),
                (
                    "province",
                    models.CharField(
                        choices=[("punjab", "Punjab"), ("sindh", "Sindh")], max_length=100
                    ),
                ),
                (
                    "district",
                    models.CharField(
                        choices=[("lahore", "Lahore"), ("faisalabad", "Faisalabad")], max_length=100
                    ),
                ),
                (
                    "department_name",
                    models.CharField(
                        choices=[("electricity", "Electricity"), ("water", "Water")], max_length=100
                    ),
                ),
                (
                    "department_type",
                    models.CharField(
                        choices=[("govt", "Government"), ("private", "Private")], max_length=100
                    ),
                ),
                ("no_of_complains_received", models.PositiveIntegerField(default=0)),
                ("no_of_complains_solved", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
    ]
