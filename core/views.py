from django.db.models import Avg
from django.shortcuts import render

from menu.models import MenuItem
from reviews.models import Review

IMG = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w=900&q=80"


def home(request):
    items = MenuItem.objects.filter(is_available=True, is_featured=True)[:4]
    dishes = [{"name": i.name, "desc": i.description, "price": i.price, "img": i.photo} for i in items]

    if not dishes:  # ডেমো (Admin থেকে Featured করলেই এটা চলে যাবে)
        dishes = [
            {"name": "Royal Kacchi Biryani", "desc": "ধীরে দমে রান্না করা বাসমতি, কোমল খাসির মাংস আর জাফরান।", "price": 450, "img": IMG.format("1565299624946-b28f40a0ae38")},
            {"name": "Smoked Beef Tenderloin", "desc": "কাঠের ধোঁয়ায় গ্রিল করা, রেড ওয়াইন সসের সাথে।", "price": 890, "img": IMG.format("1414235077428-338989a2e8c0")},
            {"name": "Garden Fresh Bowl", "desc": "মৌসুমি সবজি, অ্যাভোকাডো আর হাউস ড্রেসিং।", "price": 320, "img": IMG.format("1546069901-ba9599a7e63c")},
            {"name": "Golden Pancake Stack", "desc": "মধু, বেরি আর মাখনে সাজানো নরম প্যানকেক।", "price": 280, "img": IMG.format("1567620905732-2d1ec7ab7445")},
        ]

    approved = Review.objects.filter(is_approved=True)
    avg = approved.aggregate(a=Avg('rating'))['a']
    reviews = list(approved[:6])
    is_demo = False

    if not reviews:
        is_demo = True
        reviews = [
            {"name": "Demo Customer 1", "text": "খাবারের স্বাদ আর পরিবেশ দুটোই অসাধারণ।", "stars": "★★★★★"},
            {"name": "Demo Customer 2", "text": "ফ্যামিলি ডিনারের জন্য পারফেক্ট। সার্ভিস খুব দ্রুত।", "stars": "★★★★★"},
            {"name": "Demo Customer 3", "text": "অনলাইনে টেবিল বুক করা খুব সহজ।", "stars": "★★★★☆"},
        ]

    return render(request, 'core/home.html', {
        "dishes": dishes,
        "reviews": reviews,
        "is_demo": is_demo,
        "review_avg": round(avg, 1) if avg else None,
        "review_count": approved.count(),
        "hero_img": IMG.format("1517248135467-4c7edcad34c4").replace("w=900", "w=1920"),
        "about_img": IMG.format("1555396273-367ea4eb4db5"),
    })