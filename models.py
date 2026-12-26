import uuid
from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    username = models.SlugField(max_length=150,unique=True)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def save(self,*args,**kwargs):
        self.username = slugify(self.username)
        super().save(*args,**kwargs)

    def __str__(self):
        return self.username