from django.db import models

class Registration(models.Model):
    EVENT_CHOICES = [
        ("Web Development Workshop", "Web Development Workshop"),
        ("Tech Conference", "Tech Conference"),
        ("Design Meetup", "Design Meetup"),
    ]
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    event = models.CharField(max_length=100, choices=EVENT_CHOICES)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} — {self.event}"
