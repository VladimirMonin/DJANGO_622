---
type: lesson
status: final
created: 2026-12-13
updated: 2026-12-13
tags: [django, python, 622, templates, urls]
summary: |
  Именованные маршруты name= и тег {% url %} вместо жёстких ссылок, живой
  NoReverseMatch; полный разбор post_list.html с готовыми классами blog.css
  и веткой empty.
related: ["[[52_template_loop]]", "[[52_static_files]]", "[[51_variables_and_tags]]"]
---

# Разбор `post_list.html`: именованные маршруты и готовые классы

Вторая половина занятия собирает ленту в цельную страницу: навигация переводится с жёстких адресов на именованные маршруты, а карточки получают готовые классы `blog.css`. В этой заметке — тег `{% url %}` и полный разбор итогового шаблона.

## 📚 Именованные маршруты и тег `{% url %}`

Жёсткие адреса в ссылках (`href="/posts/"`) ломаются при любом изменении пути в `urls.py` — и в десятках шаблонов их приходится править руками. Решение — дать маршруту **имя** в `name=` и ссылаться на имя: адрес остаётся в одной точке правды, в `config/urls.py`.

```python
# config/urls.py
from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.hello, name="home"),
    path("posts/", views.post_list, name="post_list"),
]
```

В навигации шаблона жёсткий путь заменяется тегом `{% url %}` с именем маршрута в кавычках:

```html
<!-- blog/templates/blog/post_list.html -->
<nav class="nav">
    <div class="nav__links">
        <a href="{% url 'home' %}">Главная</a>
        <a href="{% url 'post_list' %}">Публикации</a>
    </div>
    <span>Публикаций в ленте: {{ posts|length }}</span>
</nav>
```

На занятии мы проверили это эффектной демонстрацией: меняем в `urls.py` путь `"posts/"` на `"articles/"`, не трогая `name="post_list"` и шаблоны, — и все ссылки на странице сами перестраиваются в `/articles/`. Возвращаем `"posts/"` обратно. Цепочка «имя в маршруте → тег в шаблоне → адрес в HTML» — на схеме:

![Схема: name="post_list" в urls.py, тег url в шаблоне и готовый адрес /posts/ в HTML](../images/52_diagram_url_tag.svg)

Схема показывает три шага слева направо: маршрут с именем, ссылку по имени и готовый HTML с настоящим адресом. Тег `{% url %}` встроен в шаблонизатор — отдельный `{% load %}` для него не нужен.

> [!warning] `NoReverseMatch`: имя маршрута не найдено
> Опечатка в имени или забытые кавычки — `{% url post_list %}` без кавычек заставляет Django искать переменную контекста `post_list` — и страница падает с `NoReverseMatch: Reverse for '...' not found`. Такую ошибку мы поймали на занятии живьём. Причина всегда одна: в `config/urls.py` нет маршрута с таким `name=` — проверяйте имена там.

## 🧪 Готовый шаблон целиком

Собираем всё занятие вместе: цикл с `forloop`, обложки через статику, категории своим циклом и меню на `{% url %}`. Вот итоговый `post_list.html`:

```html
<!-- blog/templates/blog/post_list.html -->
{% load static %}
<!DOCTYPE html>
<html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ title }}</title>
        <link rel="stylesheet" href="{% static 'blog/css/blog.css' %}">
    </head>
    <body>
        <main class="container">
            <nav class="nav">
                <div class="nav__links">
                    <a href="{% url 'home' %}">Главная</a>
                    <a href="{% url 'post_list' %}">Публикации</a>
                </div>
                <span>Публикаций в ленте: {{ posts|length }}</span>
            </nav>

            <h1>{{ title }}</h1>

            <ul class="categories">
                {% for category in categories %}
                    <li>{{ category.name }}</li>
                {% endfor %}
            </ul>

            <section id="results" class="post-list">
                {% for post in posts %}
                    <article class="post-card {% if post.rating == 3 %}post-card--featured{% endif %}">
                        {% if post.image %}
                            <img src="{% static 'blog/images/'|add:post.image %}" alt="{{ post.title }}">
                        {% else %}
                            <div class="post-card__placeholder">Без обложки</div>
                        {% endif %}

                        <p class="muted">#{{ forloop.counter }} · {{ post.category.name }}</p>
                        <h2>{{ post.title }}</h2>
                        <p>{{ post.description }}</p>
                        <p class="muted">
                            Автор: {{ post.author }} · Просмотры: {{ post.views }} · Рейтинг: {{ post.rating }}/3
                        </p>
                    </article>
                {% empty %}
                    <div class="empty-state">Нет постов для отображения.</div>
                {% endfor %}
            </section>
        </main>
    </body>
</html>
```

Разбор по частям. В `<nav>` фильтр `{{ posts|length }}` показывает размер списка прямо в меню. Список категорий — отдельный цикл по `categories`, наравне с лентой. В карточке условие `{% if post.rating == 3 %}post-card--featured{% endif %}` подставляет класс выделения ровно семи лучшим публикациям — это тот же приём условных CSS-классов, что мы делали на прошлом занятии. Мета-строка выводит номер карточки, категорию, автора, просмотры и рейтинг, а ветка `{% empty %}` честно отвечает пустому списку.

> [!tip] Проверка выделенных карточек
> После сборки откройте `/posts/` и посчитайте карточки с `post-card--featured` в DevTools → Elements: их должно быть ровно семь. Это быстрая проверка и цикла, и условия сразу.

## 📚 Готовые классы `blog.css`

Классы уже написаны в выданном `blog.css` — наша задача только расставить их в разметке. Это правило всего блока Django: стилизацию пишем один раз, дальше используем готовый набор.

| Класс | Где в шаблоне | Что оформляет |
|---|---|---|
| `container` | `<main>` | ширина страницы и отступы |
| `nav`, `nav__links` | `<nav>` | строка навигации и её ссылки |
| `categories` | `<ul>` | список категорий |
| `post-list` | `<section id="results">` | сетка карточек ленты |
| `post-card` | `<article>` | карточка публикации |
| `post-card--featured` | модификатор карточки | выделение лучших публикаций |
| `post-card__placeholder` | вместо обложки | заглушка «Без обложки» |
| `muted` | мета-строки | приглушённый текст |
| `empty-state` | ветка `{% empty %}` | сообщение пустого списка |

## 🔗 Что дальше

На следующем занятии (**№53**) общую обвязку страниц — `<head>` и `<nav>` — вынесем в один `base.html` через `{% extends %}`, карточку соберём через `{% include %}` и сделаем кликабельную страницу публикации по `<slug:post_slug>`. Домашнее задание №42 закрепляет сегодняшний материал: лента циклом, статика и навигация через `{% url %}`.
