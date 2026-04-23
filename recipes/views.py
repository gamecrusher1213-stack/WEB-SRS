from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Recipe, Category, Comment
from .forms import RecipeForm, CommentForm


def home(request):
    """Басты бет — жобаның қысқаша сипаттамасы мен навигация"""
    recent_recipes = Recipe.objects.select_related('category').all()[:6]
    categories = Category.objects.all()
    total_recipes = Recipe.objects.count()
    total_categories = Category.objects.count()
    context = {
        'recent_recipes': recent_recipes,
        'categories': categories,
        'total_recipes': total_recipes,
        'total_categories': total_categories,
    }
    return render(request, 'recipes/home.html', context)


def recipe_list(request):
    """Рецепттер тізімі — іздеу және категория бойынша фильтрация"""
    recipes = Recipe.objects.select_related('category').all()
    categories = Category.objects.all()

    # Іздеу логикасы
    search_query = request.GET.get('q', '')
    if search_query:
        recipes = recipes.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Категория бойынша фильтрация
    category_slug = request.GET.get('category', '')
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        recipes = recipes.filter(category=selected_category)

    # Күрделілік бойынша фильтрация
    difficulty = request.GET.get('difficulty', '')
    if difficulty:
        recipes = recipes.filter(difficulty=difficulty)

    context = {
        'recipes': recipes,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
        'difficulty': difficulty,
    }
    return render(request, 'recipes/recipe_list.html', context)


def recipe_detail(request, pk):
    """Бір рецепттің толық сипаттамасы бар детальды бет + пікірлер"""
    recipe = get_object_or_404(Recipe, pk=pk)
    comments = recipe.comments.all()
    comment_form = CommentForm()

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.recipe = recipe
            comment.save()
            return redirect('recipe_detail', pk=pk)

    context = {
        'recipe': recipe,
        'comments': comments,
        'comment_form': comment_form,
        'has_comments': comments.exists(),
    }
    return render(request, 'recipes/recipe_detail.html', context)


def recipe_create(request):
    """Жаңа рецепт қосу беті"""
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        if form.is_valid():
            recipe = form.save()
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()

    return render(request, 'recipes/recipe_form.html', {'form': form, 'action': 'create'})


def recipe_update(request, pk):
    """Рецептті өзгерту (Update)"""
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        form = RecipeForm(request.POST, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)

    return render(request, 'recipes/recipe_form.html', {'form': form, 'action': 'update', 'recipe': recipe})


def recipe_delete(request, pk):
    """Рецептті жою (Delete)"""
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        recipe.delete()
        return redirect('recipe_list')

    return render(request, 'recipes/recipe_confirm_delete.html', {'recipe': recipe})
