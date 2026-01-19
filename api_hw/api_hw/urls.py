from django.contrib import admin
from django.urls import path
from services import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('fortune/', views.fortune),

    path('random/', views.random_num),
    path('random/<int:start>/<int:end>/', views.random_range),
    path('random/set/<int:count>/', views.random_set),

    path('poems/random/', views.poem_random),
    
    path('authors/', views.list_all_authors),
    path('author/<str:author_name>/random/', views.poem_by_author_random),
    path('author/<str:author_name>/all/', views.list_poems_by_author),

    path('themes/', views.list_all_themes),
    path('theme/<str:theme_name>/random/', views.poem_by_theme_random),
    path('theme/<str:theme_name>/all/', views.list_poems_by_theme),
]