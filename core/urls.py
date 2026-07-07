from django.urls import path
from .views import predict_image

urlpatterns = [
    path("detect/", detect, name='detect'),
]