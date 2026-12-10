from django.contrib import admin
from .models import Category, Topping, Drink, Recipe


@admin.action(description='Отметить как активные')
def mark_active(modeladmin, request, queryset):
    queryset.update(description='Активный')


@admin.register(Drink)
class DrinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'volume_ml', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)
    readonly_fields = ('created_at',)
    actions = [mark_active]
    fieldsets = (
        ('Основное', {'fields': ('name', 'category', 'price', 'volume_ml')}),
        ('Дополнительно', {'fields': ('description', 'toppings', 'created_at')}),
    )


admin.site.register(Category)
admin.site.register(Topping)
admin.site.register(Recipe)