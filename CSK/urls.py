from django.urls import path
from CSK.views import *
app_name='Anything'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('ViceCaptain/',ViceCaptain,name='ViceCaptain'),
]