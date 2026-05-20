from django.urls import path
from cat_app.views import register, cat_stats, play_cat, feed_cat, sleeping_cat, wake_up_cat, reg_to_db

urlpatterns = [
    path('register/', register, name='register'),
    path('reg_to_db/', reg_to_db, name='reg_to_db'),
    path('cat_stats/', cat_stats, name='cat_stats'),
    path('play/', play_cat, name='play_cat'),
    path('feed/', feed_cat, name='feed_cat'),
    path('sleep/', sleeping_cat, name='sleeping_cat'),
    path('wake_up/', wake_up_cat, name='wake_up_cat'),
]
