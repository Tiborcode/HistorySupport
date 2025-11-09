from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('generate/', views.generate_quiz, name='generate_quiz'),
    path('quiz/<int:quiz_id>/', views.quiz_view, name='quiz'),
]
