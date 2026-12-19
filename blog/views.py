from django import views
from django.shortcuts import render
from django.http import HttpResponse
from dataclasses import dataclass
from .data import CATEGORIES, POSTS


@dataclass
class Post:
    title: str
    views: int
    rating: int
    is_published: bool
    tags: list[str] = None

    def short_info(self):
        return f"Заголовок: {self.title}, просмотры: {self.views}"


TITLE = "Первый пост"
VIEWS = 66
RATING = 5
IS_PUBLISHED = False
TAGS = ["django", "python", "web"]
AUTHOR = {"name": "Рик Санчес", "role": "Главный редактор"}

post = Post(
    title=TITLE, views=VIEWS, rating=RATING, is_published=IS_PUBLISHED, tags=TAGS
)

MARK = 92

GRADE = {
    "90": "Отлично",
    "80": "Хорошо",
    "70": "Удовлетворительно",
    "50": "Плохо",
    "0": "Очень плохо",
}


def hello(request):
    context = {
        "post_class": post,
        "title": TITLE,
        "views": VIEWS,
        "rating": RATING,
        "is_published": IS_PUBLISHED,
        "tags": TAGS,
        "author": AUTHOR,
        "mark": MARK,
        "grade": GRADE,
    }
    return render(request, "blog/index.html", context)


def post_list(request):
    # Фильтрация постов идет в Пайтон коде (бизнес логика остается в Python а не уходит в шаблон)
    published_posts = [post for post in POSTS if post["is_published"]]

    context = {
        "title": "Лента публикаций",
        "categories": CATEGORIES,
        "posts": published_posts,
    }

    return render(request, "blog/post_list.html", context)


from django.http import Http404


def post_detail(request, post_slug):
    # Мы создаем генераторное выражение и перебираем его пока не найдем первый пост
    # Который подходит по условию. Если нет, отдаем None
    post = next(
        (p for p in POSTS if p["is_published"] and p["slug"] == post_slug),
        None,
    )
    if post is None:
        raise Http404("Публикация не найдена")
    return render(request, "blog/post_detail.html", {"post": post})
