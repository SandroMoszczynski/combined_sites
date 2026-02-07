from django.urls import path, include
from planner_app import views, htmx_views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('list_recipes', views.SearchRecipiesView.as_view(), name="search_recipes"),
    path('list_ingredients', views.SearchIngredientsView.as_view(), name="search_ingredients"),
    path('create_recipe', views.AddRecipeView.as_view(), name="add_recipe"),
    path('update_recipe/<slug:slug>/', views.UpdateRecipeView.as_view(), name="update_recipe")
]

urlpatterns += [
    path('/add_ingredient', htmx_views.CreateIngredientView.as_view(), name="add_ingredient"),
    path('/show_recipe/<slug:slug>/', htmx_views.RecipeDetailsView.as_view(), name="show_recipe")
]
