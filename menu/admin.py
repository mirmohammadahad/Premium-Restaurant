from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count

from .models import Category, MenuItem


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 0
    fields = ('name', 'price', 'is_available', 'is_featured')
    show_change_link = True


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'item_count', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    inlines = [MenuItemInline]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_items=Count('items'))

    @admin.display(description="মোট খাবার", ordering='_items')
    def item_count(self, obj):
        return obj._items


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'name', 'category', 'price', 'is_available', 'is_featured', 'is_veg', 'is_spicy')
    list_display_links = ('thumb', 'name')
    list_editable = ('price', 'is_available', 'is_featured')
    list_filter = ('category', 'is_available', 'is_featured', 'is_veg')
    list_select_related = ('category',)
    search_fields = ('name', 'description')
    list_per_page = 20
    save_on_top = True
    readonly_fields = ('preview',)
    actions = ['make_available', 'make_unavailable', 'make_featured', 'remove_featured', 'raise_price']

    fieldsets = (
        ("🍛 খাবারের তথ্য", {'fields': ('category', 'name', 'description')}),
        ("💰 দাম", {'fields': ('price', 'old_price')}),
        ("📸 ছবি", {'fields': ('preview', 'image', 'image_url')}),
        ("⚙️ সেটিংস", {'fields': ('is_available', 'is_featured', 'is_veg', 'is_spicy', 'order')}),
    )

    @admin.display(description="ছবি")
    def thumb(self, obj):
        return format_html('<img src="{}" class="thumb" alt="">', obj.photo)

    @admin.display(description="বর্তমান ছবি")
    def preview(self, obj):
        if not obj or not obj.pk:
            return "সেভ করলে ছবি এখানে দেখা যাবে"
        return format_html('<img src="{}" class="preview" alt="">', obj.photo)

    @admin.action(description="✅ পাওয়া যাচ্ছে (Available) করো")
    def make_available(self, request, queryset):
        n = queryset.update(is_available=True)
        self.message_user(request, f"{n}টি খাবার এখন Available।")

    @admin.action(description="🚫 স্টকে নেই (Sold Out) করো")
    def make_unavailable(self, request, queryset):
        n = queryset.update(is_available=False)
        self.message_user(request, f"{n}টি খাবার Sold Out করা হয়েছে।")

    @admin.action(description="⭐ হোমপেজে দেখাও (Featured)")
    def make_featured(self, request, queryset):
        n = queryset.update(is_featured=True)
        self.message_user(request, f"{n}টি খাবার হোমপেজে যোগ হয়েছে।")

    @admin.action(description="➖ হোমপেজ থেকে সরাও")
    def remove_featured(self, request, queryset):
        n = queryset.update(is_featured=False)
        self.message_user(request, f"{n}টি খাবার হোমপেজ থেকে সরানো হয়েছে।")

    @admin.action(description="💹 দাম ১০% বাড়াও")
    def raise_price(self, request, queryset):
        for item in queryset:
            item.price = round(item.price * 1.10)
            item.save(update_fields=['price'])
        self.message_user(request, f"{queryset.count()}টি খাবারের দাম ১০% বাড়ানো হয়েছে।")