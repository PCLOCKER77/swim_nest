from django.db import models

class Notification(models.Model):

    title = models.CharField(max_length=255)

    message = models.TextField()

    created_by = models.ForeignKey('accounts.User', on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
