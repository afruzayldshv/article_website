from django.urls import path
from . import views
urlpatterns=[
    path('',views.show_home_page,name='home_page'),
    path('contacts/',views.show_contact_page,name='contact_page'),
    path('faq/', views.show_faq_page, name='faq_page'),
    path('articles/<str:article_id>/',views.show_article_page,name='article_page'),
    path('create/',views.create_article_page,name='create_article'),
    path('articles/<str:article_id>/update',views.ArticleUpdateView.as_view(),name='article_update'),
    path('articles/<str:article_id>/delete', views.ArticleDeleteView.as_view(), name='article_delete'),
    path('articles/<str:article_id>/<str:action>/',views.add_like_or_dislike,name='like_dislike'),
    path('category/<str:category_id>/',views.show_category_articles_page,name='category_articles'),
    path('comments/<int:comment_id>/',views.delete_comment,name='delete_comment'),
    path('search/',views.search,name='search')

]

