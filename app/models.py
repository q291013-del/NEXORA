from django.db import models


class Contact(models.Model):
    name = models.CharField()
    phone_number = models.CharField()
    email = models.EmailField(null=True, blank=True)
    time = models.CharField(null=True, blank=True)
    courses= models.CharField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    def __str__(self):
        return self.name