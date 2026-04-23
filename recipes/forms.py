from django import forms
from .models import Recipe, Comment


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'category', 'description', 'ingredients', 'instructions',
                  'cooking_time', 'servings', 'difficulty']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Рецепт атауын енгізіңіз'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Рецептің қысқаша сипаттамасы'}),
            'ingredients': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Әр ингредиентті жаңа жолдан жазыңыз'}),
            'instructions': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Дайындау қадамдарын жазыңыз'}),
            'cooking_time': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'servings': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'difficulty': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Рецепт атауы',
            'category': 'Категория',
            'description': 'Қысқаша сипаттама',
            'ingredients': 'Ингредиенттер',
            'instructions': 'Дайындау жолы',
            'cooking_time': 'Пісіру уақыты (минут)',
            'servings': 'Порция саны',
            'difficulty': 'Күрделілік деңгейі',
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author_name', 'text', 'rating']
        widgets = {
            'author_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Сіздің атыңыз'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Пікіріңізді жазыңыз...'}),
            'rating': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'author_name': 'Атыңыз',
            'text': 'Пікір',
            'rating': 'Баға',
        }
