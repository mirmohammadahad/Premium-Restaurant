from django.db import models


class Review(models.Model):
    RATING_CHOICES = [(i, f"{i} Star") for i in range(5, 0, -1)]

    name = models.CharField("নাম", max_length=80)
    rating = models.PositiveSmallIntegerField("রেটিং", choices=RATING_CHOICES, default=5)
    text = models.TextField("মন্তব্য", max_length=500)
    is_approved = models.BooleanField("Approved (সাইটে দেখাবে)", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def stars(self):
        return "★" * self.rating + "☆" * (5 - self.rating)

    def __str__(self):
        return f"{self.name} - {self.rating}★"