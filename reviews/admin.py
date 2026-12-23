from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'short_text', 'is_approved', 'created_at')
    list_editable = ('is_approved',)
    list_filter = ('is_approved', 'rating', 'created_at')
    search_fields = ('name', 'text')
    actions = ['approve_selected', 'unapprove_selected']

    @admin.display(description="মন্তব্য")
    def short_text(self, obj):
        return obj.text[:60] + ("..." if len(obj.text) > 60 else "")

    @admin.action(description="✅ বাছাই করা রিভিউ Approve করো")
    def approve_selected(self, request, queryset):
        queryset.update(is_approved=True)

    @admin.action(description="🚫 বাছাই করা রিভিউ Hide করো")
    def unapprove_selected(self, request, queryset):
        queryset.update(is_approved=False)