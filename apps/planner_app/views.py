from combined_admin.models import Ingredients, Recipes
from django.views.generic import CreateView, UpdateView, ListView
from planner_app.forms import RecipeForm, RecipeFormset, QuantitiesFormSet
from django.urls import reverse_lazy

class AddRecipeView(CreateView):
    form_class = RecipeFormset
    template_name = "add_recipe.html"
    success_url = reverse_lazy("search_recipes")

class UpdateRecipeView(UpdateView):
    form_class = RecipeForm
    model = Recipes
    template_name = "add_recipe.html"
    slug_field = "pk"
    success_url = reverse_lazy("search_recipes")

    def get_form(self, form_class):
        forms = {
            "recipieform": RecipeForm(),
            "quantitiesformset": QuantitiesFormSet()
        }
        return forms

class SearchRecipiesView(ListView):
    model=Recipes
    template_name = "lists/recipies_list.html"
    paginate_by = 100

class SearchIngredientsView(ListView):
    model=Ingredients
    template_name = "lists/ingredients_list.html"
    paginate_by = 100


# add week planner
"""
- 7 rows of 3 entries for the week
- select the recipie for the slot and portion size or leftovers from previous day
- sum up all ingredients
"""