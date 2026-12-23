from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import render, redirect

from .forms import ReviewForm
from .models import Review


def review_page(request):
    if request.method == 'POST':
        # spam bot ধরার জন্য লুকানো ফিল্ড (honeypot)
        if request.POST.get('website'):
            return redirect('reviews')

        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()  # is_approved=False থাকবে
            messages.success(request, "ধন্যবাদ! আপনার রিভিউ জমা হয়েছে। যাচাইয়ের পর সাইটে দেখানো হবে।")
            return redirect('reviews')
    else:
        form = ReviewForm()

    approved = Review.objects.filter(is_approved=True)
    avg = approved.aggregate(a=Avg('rating'))['a']

    return render(request, 'reviews/reviews.html', {
        'form': form,
        'reviews': approved,
        'count': approved.count(),
        'avg': round(avg, 1) if avg else None,
    })