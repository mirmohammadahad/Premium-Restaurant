from django.db import models

PLACEHOLDER = "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=600&q=60"


class Category(models.Model):
    name = models.CharField("ক্যাটাগরির নাম", max_length=60)
    icon = models.CharField("আইকন (ইমোজি)", max_length=8, blank=True, default="🍽️",
                            help_text="যেমন: 🍛 🥩 🥗 🍰 🥤")
    order = models.PositiveSmallIntegerField("ক্রম", default=0, help_text="ছোট সংখ্যা আগে দেখাবে")
    is_active = models.BooleanField("সাইটে দেখাবে", default=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "ক্যাটাগরি"
        verbose_name_plural = "ক্যাটাগরি"

    def __str__(self):
        return f"{self.icon} {self.name}"


class MenuItem(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items',
                                 verbose_name="ক্যাটাগরি")
    name = models.CharField("খাবারের নাম", max_length=100)
    description = models.TextField("বিবরণ", max_length=300, blank=True)
    price = models.PositiveIntegerField("দাম (৳)")
    old_price = models.PositiveIntegerField("আগের দাম (৳)", null=True, blank=True,
                                            help_text="ডিসকাউন্ট দেখাতে চাইলে দিন। না চাইলে ফাঁকা রাখুন।")
    image = models.ImageField("ছবি আপলোড", upload_to='menu/', blank=True)
    image_url = models.URLField("অথবা ছবির লিংক", blank=True,
                                help_text="ছবি আপলোড না করলে এই লিংক ব্যবহার হবে")
    is_available = models.BooleanField("এখন পাওয়া যাচ্ছে", default=True)
    is_featured = models.BooleanField("হোমপেজে দেখাবে", default=False)
    is_veg = models.BooleanField("নিরামিষ", default=False)
    is_spicy = models.BooleanField("ঝাল", default=False)
    order = models.PositiveSmallIntegerField("ক্রম", default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "খাবার"
        verbose_name_plural = "খাবার"

    @property
    def photo(self):
        if self.image:
            return self.image.url
        return self.image_url or PLACEHOLDER

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round((self.old_price - self.price) * 100 / self.old_price)
        return 0

    def __str__(self):
        return f"{self.name} (৳{self.price})"