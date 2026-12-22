from django.urls import path
from CSK1.views import *
app_name = "something"
urlpatterns=[
    path('captain/',captain,name='captain'),
]