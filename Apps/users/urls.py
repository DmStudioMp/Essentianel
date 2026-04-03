from django.urls import re_path
from .views import *

urlpatterns = [
    re_path('login', login),
    re_path('singup', singup),
    re_path('test_token', test_token),
]
