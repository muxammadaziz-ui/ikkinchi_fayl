from django.db import models


class Fan(models.Model):
    nomi = models.CharField(max_length=50)

    def __str__(self):
        return self.nomi


class Savol(models.Model):
    fan = models.ForeignKey(Fan, on_delete=models.CASCADE)
    savol = models.CharField(max_length=200)

    def __str__(self):
        return self.savol


class Variant(models.Model):
    savol = models.ForeignKey(Savol, on_delete=models.CASCADE)
    javob = models.CharField(max_length=100)
    togri = models.BooleanField(default=False)

    def __str__(self):
        return self.javob