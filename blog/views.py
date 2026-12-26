from django import views
from django.shortcuts import render
from django.http import HttpResponse
from dataclasses import dataclass
from .data import CATEGORIES, POSTS
from django.core.paginator import Paginator
    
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

    # 1. Добываем данные из GET параметров запроса

    # Обращаюсь к служебному объекту request
    # Заглядываю в поле GET
    # Метод get() даст мне данные по ключу если они есть или None
    # Они могут попасть туда если в запросе будут параметры
    # posts/?q=kitty&cat=sweet
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    filtered_posts = [post for post in POSTS if post["is_published"]]

    # 2. Фильтр по категории (slug)
    if cat:
        filtered_posts = [
            post for post in filtered_posts if post["category"]["slug"] == cat
        ]

    # 3. Поиск по заголовку и описанию (без учёта регистра)
    if q:
        q_lower = q.lower()
        filtered_posts = [
            post
            for post in filtered_posts
            if q_lower in post["title"].lower()
            or q_lower in post["description"].lower()
        ]

    paginator = Paginator(filtered_posts, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "title": "Лента публикаций",
        "categories": CATEGORIES,
        "page_obj": page_obj,
        "posts": filtered_posts,
        "q": q,
        "cat": cat,
        "total_count": len(filtered_posts),
    }

    template_name = ""

    if request.htmx:
        template_name = "blog/post_list.html#results"
    else:
        template_name = "blog/post_list.html"
        
    return render(request, template_name, context)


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
