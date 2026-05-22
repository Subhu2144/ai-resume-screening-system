from django.db import models


class Candidate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    resume = models.FileField(upload_to='resumes/')

    extracted_skills = models.TextField(blank=True, null=True)
    missing_skills = models.TextField(blank=True, null=True)

    score = models.FloatField(default=0)

    experience = models.CharField(max_length=100, blank=True, null=True)
    education = models.CharField(max_length=200, blank=True, null=True)

    job_match = models.FloatField(default=0)

    def __str__(self):
        return self.name