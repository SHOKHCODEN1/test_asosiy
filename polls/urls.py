from django.urls import path
from .views import *

urlpatterns = [
    path('category/', CategoryListApiView.as_view()),
    path('product/', ProductCreateApiView.as_view()),
    path('customer/', CustomerDeleteApiView.as_view()),
    path('order/', OrderEditApiView.as_view()),
    path('orderitem_detail/<int:pk>/', OrderItemDetailApiView.as_view()),
]
