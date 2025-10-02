from apps.main.models import Category,QuestionAnswer
from django.template import Library

register=Library()

@register.simple_tag()
def get_categories():
    categories=Category.objects.all()
    total_articles=0
    for category in categories:
        categories_article_total=category.article_set.all().count()
        total_articles+=categories_article_total
    return categories,total_articles

@register.simple_tag()
def get_faqs():
    return QuestionAnswer.objects.all()
