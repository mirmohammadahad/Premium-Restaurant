from django.shortcuts import render

IMG = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w=900&q=80"

def home(request):
    dishes = [
        {"name": "Royal Kacchi Biryani", "desc": "ধীরে দমে রান্না করা বাসমতি, কোমল খাসির মাংস আর জাফরান।", "price": 450, "img": IMG.format("1565299624946-b28f40a0ae38")},
        {"name": "Smoked Beef Tenderloin", "desc": "কাঠের ধোঁয়ায় গ্রিল করা, রেড ওয়াইন সসের সাথে।", "price": 890, "img": IMG.format("1414235077428-338989a2e8c0")},
        {"name": "Garden Fresh Bowl", "desc": "মৌসুমি সবজি, অ্যাভোকাডো আর হাউস ড্রেসিং।", "price": 320, "img": IMG.format("1546069901-ba9599a7e63c")},
        {"name": "Golden Pancake Stack", "desc": "মধু, বেরি আর মাখনে সাজানো নরম প্যানকেক।", "price": 280, "img": IMG.format("1567620905732-2d1ec7ab7445")},
    ]
    reviews = [
        {"name": "Rahim Uddin", "text": "খাবারের স্বাদ আর পরিবেশ দুটোই অসাধারণ। বিরিয়ানিটা জীবনে খাওয়া সেরাদের একটা।", "stars": 5},
        {"name": "Nusrat Jahan", "text": "ফ্যামিলি ডিনারের জন্য পারফেক্ট। সার্ভিস খুব দ্রুত আর বিনয়ী।", "stars": 5},
        {"name": "Tanvir Ahmed", "text": "অনলাইনে টেবিল বুক করা এত সহজ, গেলাম আর সাথে সাথে বসতে পারলাম।", "stars": 5},
    ]
    return render(request, 'core/home.html', {"dishes": dishes, "reviews": reviews,
        "hero_img": IMG.format("1517248135467-4c7edcad34c4").replace("w=900", "w=1920"),
        "about_img": IMG.format("1555396273-367ea4eb4db5")})