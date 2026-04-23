#!/usr/bin/env python
"""
Тестілік деректерді қосу скрипті
Іске қосу: python seed_data.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipes_project.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from recipes.models import Category, Recipe, Comment

print("Тестілік деректер қосылуда...")

# Категориялар
categories_data = [
    {'name': 'Негізгі тағамдар', 'slug': 'main-dishes', 'description': 'Күнделікті негізгі тағамдар'},
    {'name': 'Десерттер', 'slug': 'desserts', 'description': 'Тәтті тағамдар мен кәмпиттер'},
    {'name': 'Сорпалар', 'slug': 'soups', 'description': 'Жылы сорпалар мен шорпалар'},
    {'name': 'Салаттар', 'slug': 'salads', 'description': 'Жеңіл және пайдалы салаттар'},
]

categories = {}
for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(slug=cat_data['slug'], defaults=cat_data)
    categories[cat.slug] = cat
    print(f"  Категория: {cat.name}")

# Рецепттер (кемінде 5)
recipes_data = [
    {
        'title': 'Бешбармақ',
        'category': categories['main-dishes'],
        'description': 'Қазақтың дәстүрлі ұлттық тағамы — жылқы немесе қой етімен жасалған мейрамдық ас.',
        'ingredients': '1 кг қой еті\n500 г жуан кеспе (бесбармақ жайма)\n3 дана пияз\n1 шт сәбіз\n2 шт картоп\nТұз, бұрыш дәміне қарай\nЖасымдықтар (кинза, петрушка)',
        'instructions': 'Етті суық суға салып, қайнатыңыз. Қайнағаннан кейін көбігін алып тастаңыз.\nЕтке тұз, пияз, сәбіз қосып, 2-2.5 сағат пісіріңіз.\nЕтті сорпадан алып, суытыңыз. Сүйектен бөліп, ірі тіліп кесіңіз.\nБесбармақ жайманы сорпада 10-15 минут пісіріңіз.\nПиязды сақиналап кесіп, сорпа құйып, 5 минут демдеңіз.\nТабаққа жайманы төсеп, үстіне ет пен пиазды салыңыз.\nҮстіне сорпа құйып, жасымдықтармен безендіріп беріңіз.',
        'cooking_time': 180,
        'servings': 6,
        'difficulty': 'hard',
    },
    {
        'title': 'Плов',
        'category': categories['main-dishes'],
        'description': 'Өзбекше дәстүрлі плов — сарымай, ет, сәбіз және күріштен жасалған дәмді тағам.',
        'ingredients': '500 г қой еті немесе тауық еті\n2 стакан күріш\n3 дана сәбіз (ірі тілінген)\n2 дана пияз\n1 бас сарымсақ\n150 мл өсімдік майы\nЗира, куркума, тұз, бұрыш\n800 мл су',
        'instructions': 'Майды қызарыңыз. Пиязды алтын түске дейін қуырыңыз.\nЕтті қосып, қабырғаларын қуырыңыз.\nСәбізді жіңішке жолақтап кесіп, қосыңыз. 10 минут пісіріңіз.\nДәмдеуіштерді, тұзды қосыңыз.\nЖуылған күрішті үстіне тегіс тарату. Су қосыңыз.\nОрташа отта 20-25 минут, ақырында 10 минут буда пісіріңіз.',
        'cooking_time': 70,
        'servings': 4,
        'difficulty': 'medium',
    },
    {
        'title': 'Шұрпа (Сорпа)',
        'category': categories['soups'],
        'description': 'Дәстүрлі қазақ сорпасы — пияз, картоп және сәбізбен жасалған нәрлі ет сорпасы.',
        'ingredients': '700 г қой немесе сиыр еті\n4 дана картоп\n2 дана пияз\n2 дана сәбіз\n2 дана қызанақ\n2 л су\nЛавр жапырағы, тұз, бұрыш\nЖасымдықтар',
        'instructions': 'Етті суға салып, қайнатыңыз. Көбігін алып тастаңыз.\n1.5 сағат орташа отта пісіріңіз.\nКартоп пен сәбізді ірілеп тіліңіз, қосыңыз.\nПиязды жарты сақинаға кесіп, қосыңыз.\nКөкөністер жұмсарғанша 20-25 минут пісіріңіз.\nДәмдеуіштерді қосып, жасымдықпен беріңіз.',
        'cooking_time': 120,
        'servings': 5,
        'difficulty': 'easy',
    },
    {
        'title': 'Баурсак',
        'category': categories['desserts'],
        'description': 'Қазақтың дәстүрлі қуырылған нан бұйымы — дастарханның безені.',
        'ingredients': '3 стакан ұн\n1 стакан жылы сүт\n2 жұмыртқа\n1 ас қасық қант\n1 шай қасық тұз\n1 шай қасық құрғақ ашытқы\n50 г сары май\nҚуыруға өсімдік майы',
        'instructions': 'Ашытқыны жылы сүтте ерітіңіз. 10 минут тұрыңыз.\nЖұмыртқа, қант, тұз, еріген майды қосыңыз.\nҰнды біртіндеп қосып, иілген қамыр жасаңыз.\nЖылы жерде 1 сағат ұстаңыз.\nҚамырды 1 см қалыңдықта жайып, шаршы кесіңіз.\nМайды қыздырып, алтын түске дейін қуырыңыз.\nСалфеткаға салып, артық майды кетіріңіз.',
        'cooking_time': 90,
        'servings': 8,
        'difficulty': 'medium',
    },
    {
        'title': 'Шопан Сәлем (Нан сарымсақпен)',
        'category': categories['salads'],
        'description': 'Жеңіл және пайдалы салат — қиярмен, қызанақпен және жасымдықтармен.',
        'ingredients': '3 дана қияр\n3 дана қызанақ\n1 дана пияз\n1 деметке петрушка\n1 деметке укроп\n3 ас қасық зәйтүн майы\n1 ас қасық сірке\nТұз, бұрыш дәміне қарай',
        'instructions': 'Қиярды жарты сақинаға кесіңіз.\nҚызанақты кубик кесіңіз.\nПиязды жіңішке сақинаға кесіңіз.\nЖасымдықтарды ұсақтаңыз.\nБарлығын аралстырыңыз.\nМайды, сірке, тұз, бұрышты қосып, шайқаңыз.\nБеруге дейін 10 минут демдеңіз.',
        'cooking_time': 15,
        'servings': 3,
        'difficulty': 'easy',
    },
    {
        'title': 'Манты',
        'category': categories['main-dishes'],
        'description': 'Орта Азиялық дәстүрлі ет пен пиязды тіс қамырда буда пісірілген тағам.',
        'ingredients': '3 стакан ұн\n1 жұмыртқа\n150 мл су\n1 шай қасық тұз (қамырға)\n500 г қой еті (фарш)\n3 дана пияз\n1 шай қасық зира\nТұз, бұрыш (толтыруға)',
        'instructions': 'Қамырды илеп, 30 минут демдеңіз.\nЕтті ұсақ кесіп, пиязды турап аралстырыңыз.\nДәмдеуіштер қосыңыз.\nҚамырды жіңішке жайып, 10x10 см шаршы кесіңіз.\nОртасына толтырма салып, шеттерін жабыңыз.\nМанты-қазанда 40 минут буда пісіріңіз.\nҚаймақ немесе сарымсақты сорпамен беріңіз.',
        'cooking_time': 90,
        'servings': 5,
        'difficulty': 'medium',
    },
]

recipes = []
for r_data in recipes_data:
    recipe, created = Recipe.objects.get_or_create(title=r_data['title'], defaults=r_data)
    recipes.append(recipe)
    print(f"  Рецепт: {recipe.title}")

# Пікірлер (байланысты кестеде кемінде 3 жазба)
comments_data = [
    {'recipe': recipes[0], 'author_name': 'Айгерім', 'text': 'Өте дәмді болды! Отбасым өте ұнатты. Рахмет!', 'rating': 5},
    {'recipe': recipes[0], 'author_name': 'Нұрлан', 'text': 'Дәстүрлі рецепт, нәтиже тамаша болды.', 'rating': 5},
    {'recipe': recipes[1], 'author_name': 'Зарина', 'text': 'Плов өте дәмді шықты. Дәмдеуіштер өте орнымен.', 'rating': 4},
    {'recipe': recipes[1], 'author_name': 'Асет', 'text': 'Бірінші рет жасадым, нүсқаулар өте нақты.', 'rating': 5},
    {'recipe': recipes[2], 'author_name': 'Гүлназ', 'text': 'Сорпа өте нәрлі шықты. Суыққа жақсы!', 'rating': 5},
    {'recipe': recipes[3], 'author_name': 'Данияр', 'text': 'Баурсак алтын түске кірді, мақтанамын!', 'rating': 4},
    {'recipe': recipes[4], 'author_name': 'Мадина', 'text': 'Жеңіл жасалатын салат. Жазда жиі жасаймын.', 'rating': 4},
]

for c_data in comments_data:
    comment, created = Comment.objects.get_or_create(
        recipe=c_data['recipe'],
        author_name=c_data['author_name'],
        defaults=c_data
    )
    if created:
        print(f"  Пікір: {comment.author_name} → {comment.recipe.title}")

print("\n✅ Тестілік деректер сәтті қосылды!")
print(f"   Категориялар: {Category.objects.count()}")
print(f"   Рецепттер: {Recipe.objects.count()}")
print(f"   Пікірлер: {Comment.objects.count()}")
