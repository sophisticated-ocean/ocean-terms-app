from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('terms-list', views.terms_list),
    path('add-term', views.add_term),
    path('send-term', views.send_term),
    path('stats', views.show_stats),
    path('quiz', views.quiz),
    path('check-quiz', views.check_quiz),
    path('random-term', views.random_term),
]