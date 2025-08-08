from django.db import models
from django.core.exceptions import ValidationError
import os

def validate_resume_file(value):
    ext = os.path.splitext(value.name)[1]
    valid_extensions = ['.pdf', '.doc', '.docx']
    if ext.lower() not in valid_extensions:
        raise ValidationError('Unsupported file type. Allowed: .pdf, .doc, .docx')

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    file = models.FileField(upload_to='resumes/', validators=[validate_resume_file])

    def __str__(self):
        return f"{self.name} - {self.email}"
