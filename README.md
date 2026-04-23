# 🍽️ Рецепттер Платформасы — Django CRUD жобасы

## СӨЖ 3 — Fullstack Django жобасы

**Тақырып:** Рецепттер платформасы

---

## Іске қосу нұсқаулары

### 1. Django орнату
```bash
pip install django
```

### 2. Дерекқор миграцияларын іске қосу
```bash
python manage.py migrate
```

### 3. Тестілік деректер қосу
```bash
python seed_data.py
```

### 4. Веб-серверді іске қосу
```bash
python manage.py runserver
```

### 5. Браузерде ашу
```
http://127.0.0.1:8000/
```

### 6. Әкімші панелі (қосымша)
```bash
python manage.py createsuperuser
http://127.0.0.1:8000/admin/
```

---

## Жоба құрылымы

```
recipes_platform/
├── manage.py
├── requirements.txt
├── seed_data.py              ← Тестілік деректер
├── recipes_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── recipes/
    ├── models.py             ← 3 модель: Category, Recipe, Comment
    ├── views.py              ← CRUD views
    ├── urls.py               ← URL маршруттары
    ├── forms.py              ← 2 форма
    ├── admin.py
    ├── migrations/
    ├── templates/recipes/
    │   ├── base.html         ← Негізгі шаблон
    │   ├── home.html         ← Басты бет
    │   ├── recipe_list.html  ← Рецепттер тізімі
    │   ├── recipe_detail.html← Толық сипаттама
    │   ├── recipe_form.html  ← Қосу/өзгерту формасы
    │   └── recipe_confirm_delete.html
    └── static/recipes/css/
        └── style.css
```

---

## Техникалық талаптар орындалуы

| Талап | Орындалуы |
|-------|-----------|
| Django негізінде | ✅ |
| 3 байланысты модель | ✅ Category, Recipe, Comment |
| ForeignKey байланыс | ✅ Recipe→Category, Comment→Recipe |
| SQLite + миграциялар | ✅ |
| 5+ жазба + 3+ байланысты | ✅ 6 рецепт, 4 категория, 7 пікір |
| Басты бет | ✅ |
| Объектілер тізімі | ✅ |
| Детальды бет | ✅ |
| Форма арқылы қосу беті | ✅ |
| base.html + мұрагерлеу | ✅ |
| {% extends %}, {% static %} | ✅ |
| {{ }}, {% for %}, {% if %} | ✅ |
| {% url %} | ✅ |
| 2 форма | ✅ RecipeForm + CommentForm |
| POST + csrf_token + is_valid() | ✅ |
| Create + Read | ✅ |
| Update + Delete | ✅ (қосымша) |
| Логикалық элемент | ✅ Іздеу, фильтрация, деректер жоқ хабарлама |
| Таза интерфейс | ✅ |
