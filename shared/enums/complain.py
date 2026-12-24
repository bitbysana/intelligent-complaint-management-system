from django.db import models


class ComplainStatus(models.TextChoices):
    AWAITING = "awaiting", "Awaiting department"
    PENDING = "pending", "Pending"
    RESPONDED = "responded", "Responded"
    SOLVED = "solved", "Solved"
