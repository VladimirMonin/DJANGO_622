from django.db import models


class Category(models.Model):
    """Рубрика публикаций блога."""

    name = models.CharField(verbose_name="Название", max_length=100)
    slug = models.SlugField(verbose_name="Слаг", max_length=100, unique=True)
    description = models.TextField(verbose_name="Описание", blank=True)
    

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["id"]

    def __str__(self):
        return self.name


class Post(models.Model):
    """Публикация блога. Связь «один ко многим» с Category."""

    title = models.CharField(verbose_name="Заголовок", max_length=200)
    slug = models.SlugField(verbose_name="Слаг", max_length=200, unique=True)
    text = models.TextField(verbose_name="Текст")
    category = models.ForeignKey(
        Category,
        verbose_name="Категория",
        on_delete=models.PROTECT,
        related_name="posts",
    )

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["id"]

    def __str__(self):
        return self.title


"""
СОЗДАНИЕ КАТЕГОРИЙ 

c1 = Category.objects.create(name="Наука без страховки", slug="science-without-insurance", description="Опыты Рика")
c2 = Category.objects.create(name="Полевые приключения", slug="field-adventures")
c3 = Category.objects.create(name="Семейные катастрофы", slug="family-disasters")




p1 = Post.objects.create(title="Портальная пушка", slug="portal-gun", text="Инструкция по сборке портальной пушки.", category=c1)

p2 = Post.objects.create(title="Коробка Мисиксов", slug="meeseeks-box", text="Не просите сложные задачи.", category=c2)

p3 = Post.objects.create(title="Анатомический парк", slug="anatomy-park", text="Экскурсия по парку внутри человека.", category=c2)

ЧТЕНИЕ ТАБЛИЦЫ И ОДНОЙ ЗАПИСИ

Category.objects.all()
Post.objects.all()
cat1 = Category.objects.get(id=1)

cat1
cat1.name
cat1.slug
cat1.description

----------
cat2 = Category.objects.get(id=2)
cat2.posts.all()  # все публикации категории c2
cat2.posts.count()  # количество публикаций категории c2


ОБНОВЛЕНИЕ ЗАПИСИ (UPDATE)
cat1.name = "Наука и эксперименты"  # SQL НЕ ушёл! Изменилось только в памяти Python
cat1.save()                         # Улетел UPDATE в базу

ОБХОД СВЯЗИ ВПЕРЁД (ОТ ПОСТА К КАТЕГОРИИ)
p2 = Post.objects.get(id=2)
p2.category         # <Category: Полевые приключения>
p2.category.name    # 'Полевые приключения'

ЗАЩИТА БАЗЫ (ДВА ОТКАЗА + УДАЛЕНИЕ ПУСТОЙ)
Post.objects.create(title="Без категории", slug="no-cat", text="Не сохранится")  # → IntegrityError (NOT NULL)
cat2.delete()       # → ProtectedError (в категории есть посты, сработал on_delete=PROTECT)

# А пустая категория (без постов) удаляется спокойно:
empty_cat = Category.objects.create(name="Тест", slug="test-cat")
empty_cat.delete()  # → (1, {'blog.Category': 1})"""