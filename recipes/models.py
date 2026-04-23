from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Атауы')
    slug = models.SlugField(unique=True, verbose_name='URL')
    description = models.TextField(blank=True, verbose_name='Сипаттама')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категориялар'
        ordering = ['name']

    def __str__(self):
        return self.name


class Recipe(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Оңай'),
        ('medium', 'Орташа'),
        ('hard', 'Қиын'),
    ]

    title = models.CharField(max_length=200, verbose_name='Тақырыбы')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='recipes',
        verbose_name='Категория'
    )
    description = models.TextField(verbose_name='Қысқаша сипаттама')
    ingredients = models.TextField(verbose_name='Ингредиенттер')
    instructions = models.TextField(verbose_name='Дайындау жолы')
    cooking_time = models.PositiveIntegerField(verbose_name='Пісіру уақыты (мин)')
    servings = models.PositiveIntegerField(default=4, verbose_name='Порция саны')
    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='medium',
        verbose_name='Күрделілік'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Жасалған уақыт')

    class Meta:
        verbose_name = 'Рецепт'
        verbose_name_plural = 'Рецепттер'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Comment(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='Рецепт'
    )
    author_name = models.CharField(max_length=100, verbose_name='Автор аты')
    text = models.TextField(verbose_name='Пікір мәтіні')
    rating = models.PositiveSmallIntegerField(
        choices=[(i, str(i)) for i in range(1, 6)],
        default=5,
        verbose_name='Баға (1-5)'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Жасалған уақыт')

    class Meta:
        verbose_name = 'Пікір'
        verbose_name_plural = 'Пікірлер'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author_name} — {self.recipe.title}'
