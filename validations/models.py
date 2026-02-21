from django.conf import settings
from django.db import models

class Validation(models.Model):

    class Status(models.TextChoices):
        DRAFT = "DRAFT"
        PROCESSED = "PROCESSED"
        ERROR = "ERROR"

    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)

    extracted_key = models.CharField(max_length=50, blank=True, default="")
    extracted_value = models.CharField(max_length=100, blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="validations"
    )

    file = models.FileField(upload_to="validations/", null=True, blank=True)

    def __str__(self):
        return f"{self.id} - {self.title}"