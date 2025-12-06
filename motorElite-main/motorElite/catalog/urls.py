
from django.urls import path
from .views import BrowseView

app_name = "catalog"
urlpatterns = [
    path('browse/', BrowseView.as_view(), name='browse'),
]
