from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Атауы')),
                ('slug', models.SlugField(unique=True, verbose_name='URL')),
                ('description', models.TextField(blank=True, verbose_name='Сипаттама')),
            ],
            options={
                'verbose_name': 'Категория',
                'verbose_name_plural': 'Категориялар',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Recipe',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Тақырыбы')),
                ('description', models.TextField(verbose_name='Қысқаша сипаттама')),
                ('ingredients', models.TextField(verbose_name='Ингредиенттер')),
                ('instructions', models.TextField(verbose_name='Дайындау жолы')),
                ('cooking_time', models.PositiveIntegerField(verbose_name='Пісіру уақыты (мин)')),
                ('servings', models.PositiveIntegerField(default=4, verbose_name='Порция саны')),
                ('difficulty', models.CharField(choices=[('easy', 'Оңай'), ('medium', 'Орташа'), ('hard', 'Қиын')], default='medium', max_length=10, verbose_name='Күрделілік')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Жасалған уақыт')),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='recipes', to='recipes.category', verbose_name='Категория')),
            ],
            options={
                'verbose_name': 'Рецепт',
                'verbose_name_plural': 'Рецепттер',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Comment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('author_name', models.CharField(max_length=100, verbose_name='Автор аты')),
                ('text', models.TextField(verbose_name='Пікір мәтіні')),
                ('rating', models.PositiveSmallIntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')], default=5, verbose_name='Баға (1-5)')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Жасалған уақыт')),
                ('recipe', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='comments', to='recipes.recipe', verbose_name='Рецепт')),
            ],
            options={
                'verbose_name': 'Пікір',
                'verbose_name_plural': 'Пікірлер',
                'ordering': ['-created_at'],
            },
        ),
    ]
