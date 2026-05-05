from django.db import models

class Job(models.Model):
    STATUS_CHOICES = [
        ('Posted', 'Posted'),
        ('Updated', 'Updated'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    role = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Posted')
    date = models.DateField(auto_now_add=True)
    is_flagged = models.BooleanField(default=False)

    location = models.CharField(max_length=255, blank=True, null=True)
    experience = models.CharField(max_length=100, blank=True, null=True)
    salary = models.CharField(max_length=100, blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    openings = models.IntegerField(blank=True, null=True)
    applicants = models.CharField(max_length=50, blank=True, null=True)

    skills = models.JSONField(default=list, blank=True, null=True)

    def __str__(self):
        return f"{self.role} - {self.company}"
