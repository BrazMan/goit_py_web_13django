from django.db import models

# Create your models here.
class Author(models.Model):
    fullname = models.CharField(max_length=75, null=False)
    born_date = models.CharField(max_length=30)
    born_location = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.fullname

class Tag(models.Model):
    tag = models.CharField(max_length=50, null=False, unique=True)

    def __str__(self):
        return self.tag

class Quote(models.Model):
    tags = models.ManyToManyField(Tag)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, default=None, null=True)
    quote = models.TextField(null=False, unique=True)

    def __str__(self):
        return self.quote
