from django import forms
from combined_admin.models import Recipes, Quantities, Ingredients

class RecipeForm(forms.ModelForm):
    quantities = forms.JSONField(widget=forms.HiddenInput)
    class Meta:
        model = Recipes
        fields = "__all__"


QuantitiesFormSet = forms.modelformset_factory(Quantities, fields="__all__")


RecipeFormset = forms.formset_factory(RecipeForm, QuantitiesFormSet)