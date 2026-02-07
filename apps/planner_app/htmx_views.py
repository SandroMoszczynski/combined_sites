from django.views.generic import CreateView, DetailView
from combined_admin.models import Ingredients, Recipes
from django.urls import reverse_lazy

class CreateIngredientView(CreateView):
    model=Ingredients
    template_name="htmx/add_ingredient.html"
    fields = "__all__"
    success_url = reverse_lazy("add_ingredient")

class RecipeDetailsView(DetailView):
    model = Recipes
    template_name="htmx/show_recipe.html"
    fields = "__all__"
    slug_field = "pk"