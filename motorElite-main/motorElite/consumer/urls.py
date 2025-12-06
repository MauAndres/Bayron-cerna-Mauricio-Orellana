from django.urls import path
from .views import ConsumeAPIView

app_name = 'consumer'

urlpatterns = [
    path('', ConsumeAPIView.as_view(), name='list'),
]
