from django.db import models
from django.contrib.auth.models import User

# Contact form data
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Home page data example (you can modify structure anytime)
class HomeContent(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='home_images/', null=True, blank=True)

    def __str__(self):
        return self.title
