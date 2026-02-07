from django.db import models
from django.core.validators import MaxValueValidator

class WildMagicTable(models.Model):
    dice_value = models.IntegerField(validators=[MaxValueValidator(100)])
    effect = models.TextField()
    enabled = models.BooleanField(default=True)
    urls = models.URLField(null=True)

class Files(models.Model):

    class Meta:
        get_latest_by = 'upload_date'

    file = models.FileField()
    tag = models.CharField(max_length=10, blank=True, null=True)
    upload_date = models.DateTimeField(auto_now_add=True)

"""
Planner Models
"""

class IngredientType(models.IntegerChoices):
    CANNED = 0, "canned"
    DRIED = 1, "dried"
    FRESH = 2, "fresh"
    FROZEN = 3, "frozen"

class CategoryType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class IngredientLocation(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class Ingredients(models.Model):
    name = models.CharField(max_length=100)
    ingredient_type = models.IntegerField(choices=IngredientType.choices)
    location = models.ForeignKey(IngredientLocation, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(default="")

    class Meta:
        ordering = ["-pk"]

    def __str__(self):
        return f"{self.name} - {self.get_ingredient_type_display()}"

class Recipes(models.Model):
    name = models.CharField(max_length=100)
    category = models.ManyToManyField(CategoryType)
    description = models.TextField()
    instructions = models.TextField()
    no_portions = models.FloatField(default=1)
    ingredients = models.ManyToManyField(Ingredients, through="Quantities")
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def get_categories_list(self):
        return [cat.name for cat in self.category.all()]

    class Meta:
        ordering = ["-created_at"]

class Quantities(models.Model):
    whole_number = models.IntegerField(null=True, blank=True, help_text="number if whole object")
    weight = models.FloatField(null=True, blank=True, help_text="grams")
    volume = models.FloatField(null=True, blank=True, help_text="millilitres")
    ingredient = models.ForeignKey(Ingredients, on_delete=models.PROTECT)
    recipe =models.ForeignKey(Recipes, on_delete=models.PROTECT)
