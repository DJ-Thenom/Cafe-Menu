from django.db import models

class Tag(models.Model):
    Name = models.TextField(max_length=128, null=False)

    def __str__(self):
        return self.Name
        
class Catorogy(models.Model):
    Name = models.TextField(max_length=128, null=False)

    def __str__(self):
        return self.Name

class Products(models.Model):
    Name = models.TextField(max_length=128, null=False)
    tags = models.ManyToManyField(Tag)
    catorogy = models.ForeignKey(Catorogy, on_delete=models.CASCADE)

    def __str__(self):
        return self.Name
