from django.core.management.base import BaseCommand

from menu.models import Category, MenuItem

U = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w=900&q=80"

# (নাম, বিবরণ, দাম, আগের দাম, ছবির ID, নিরামিষ, ঝাল, featured)
DATA = [
    ("🍛", "Main Course", [
        ("Royal Kacchi Biryani", "ধীরে দমে রান্না করা বাসমতি, কোমল খাসির মাংস আর জাফরান।", 450, 520, "1565299624946-b28f40a0ae38", False, True, True),
        ("Creamy Pasta Alfredo", "ক্রিমি সস, মাশরুম আর পারমেজান চিজের পাস্তা।", 380, None, "1473093295043-cdd812d0e601", True, False, False),
        ("Chef's Special Platter", "শেফের বিশেষ আইটেম, সাথে সাইড ডিশ।", 520, None, "1504674900247-0877df9cc836", False, False, False),
    ]),
    ("🥩", "Grill & Steak", [
        ("Smoked Beef Tenderloin", "কাঠের ধোঁয়ায় গ্রিল করা, রেড ওয়াইন সসের সাথে।", 890, 990, "1414235077428-338989a2e8c0", False, False, True),
        ("Grilled Seekh Kebab", "মশলাদার সিক কাবাব, পুদিনা চাটনি সহ।", 420, None, "1555939594-58d7cb561ad1", False, True, False),
        ("Ribeye Steak", "জুসি রিবআই, মাখন আর হার্বসের স্বাদে।", 1100, None, "1544025162-d76694265947", False, False, False),
    ]),
    ("🥗", "Starters & Salad", [
        ("Garden Fresh Bowl", "মৌসুমি সবজি, অ্যাভোকাডো আর হাউস ড্রেসিং।", 320, None, "1546069901-ba9599a7e63c", True, False, True),
        ("Greek Salad", "ফেটা চিজ, জলপাই আর তাজা শসার সালাদ।", 290, None, "1540189549336-e6e99c3679fe", True, False, False),
        ("Veggie Power Bowl", "কুইনোয়া, ছোলা আর রোস্টেড সবজি।", 340, None, "1512621776951-a57141f2eefd", True, False, False),
    ]),
    ("🍰", "Desserts", [
        ("Golden Pancake Stack", "মধু, বেরি আর মাখনে সাজানো নরম প্যানকেক।", 280, None, "1567620905732-2d1ec7ab7445", True, False, True),
        ("Chocolate Lava Cake", "ভেতরে গলানো চকলেট, সাথে ভ্যানিলা আইসক্রিম।", 260, 300, "1578985545062-69928b1d9587", True, False, False),
        ("Berry Ice Cream", "তাজা বেরির স্বাদে হোমমেড আইসক্রিম।", 220, None, "1563805042-7684c019e1cb", True, False, False),
    ]),
]


class Command(BaseCommand):
    help = "ডেমো মেনু ডেটা তৈরি করে"

    def handle(self, *args, **options):
        created = 0
        for i, (icon, cat_name, items) in enumerate(DATA):
            cat, _ = Category.objects.get_or_create(name=cat_name, defaults={"icon": icon, "order": i})
            for j, (name, desc, price, old, photo, veg, spicy, featured) in enumerate(items):
                _, was_created = MenuItem.objects.get_or_create(
                    category=cat, name=name,
                    defaults=dict(description=desc, price=price, old_price=old,
                                  image_url=U.format(photo), is_veg=veg, is_spicy=spicy,
                                  is_featured=featured, order=j),
                )
                created += was_created
        self.stdout.write(self.style.SUCCESS(f"✅ {created}টি নতুন খাবার যোগ হয়েছে।"))