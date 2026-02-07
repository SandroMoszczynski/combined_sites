from django.contrib import admin

from combined_admin.models import *
from django.contrib import admin

class WildMagicTableAdmin(admin.ModelAdmin):
    list_display = ("dice_value", "effect", "enabled")

class FilesAdmin(admin.ModelAdmin):
    list_display = ("tag", "file", "upload_date")

class IngredientsAdmin(admin.ModelAdmin):
    list_display = ("name", "ingredient_type", "location")

class RecipieseAdmin(admin.ModelAdmin):
    list_display = ("name", "no_portions")

class CategoryTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "description")

class QuantitiesAdmin(admin.ModelAdmin):
    list_display = ("pk", "whole_number", "weight", "volume")

class IngredientLocationAdmin(admin.ModelAdmin):
    list_display = ("name", "description")

admin.site.register(WildMagicTable, WildMagicTableAdmin)
admin.site.register(Files, FilesAdmin)
admin.site.register(Ingredients, IngredientsAdmin)
admin.site.register(Recipes, RecipieseAdmin)
admin.site.register(Quantities, QuantitiesAdmin)
admin.site.register(IngredientLocation, IngredientLocationAdmin)
admin.site.register(CategoryType, CategoryTypeAdmin)