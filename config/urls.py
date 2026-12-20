from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.hello, name="home"),
    path("posts/", views.post_list, name="post_list"),
    path("posts/<slug:post_slug>/", views.post_detail, name="post_detail"),
]


"""
В Django есть 5 встроенных конвертеров маршрутов:

- slug — строка из латинских букв, цифр, дефисов и подчёркиваний.
  Пример: /posts/recept-cheburekov/ -> "recept-cheburekov" (str)

- int — целое неотрицательное число (0 и больше), сразу преобразуется в int.
  Пример: /posts/42/ -> 42 (int)

- str — любая непустая строка без символа '/'. Используется по умолчанию, если конвертер не указан.
  Пример: /users/ivan_petrov/ -> "ivan_petrov" (str)

- uuid — уникальный идентификатор в формате UUID (строчными буквами с дефисами).
  Пример: /orders/075194d3-6885-417e-a8a8-6c931e272f00/ -> UUID(...)

- path — любая непустая строка, включая вложенные слэши '/'.
  Пример: /files/docs/2026/recept.pdf/ -> "docs/2026/recept.pdf" (str)

ЧЕМ ОТЛИЧАЕТСЯ ПУТЬ НА САЙТЕ С КОНВЕРТЕРОМ ОТ GET-ПАРАМЕТРОВ?

GET запрос с параметрами упаковывает браузер из данных из формы или иным способом
Конвертеры путей обатываем уже мы

При GET параметрах, у нас всегда есть ? и пары ключ значение разделенные &. Например:
/posts/?q=kitty&cat=sweet

При конвертерах путей, у нас всегда есть слэш и путь к ресурсу. Например:
/posts/recept-cheburekov/

Тут уже не будут использоваться & ?

"""
