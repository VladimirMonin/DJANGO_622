from django import template

register = template.Library()

RATING_LABELS = {
    3: "Хит (3/3)",
    2: "Хорошо (2/3)",
    1: "На любителя (1/3)",
}


@register.filter
def rating_label(value):
    try:
        score = int(value)
    except (TypeError, ValueError):
        return "Без оценки"
    return RATING_LABELS.get(score, "Без оценки")