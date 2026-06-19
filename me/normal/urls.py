from django.urls import path
from .import views

urlpatterns=[
    path('', views.create_view.as_view()),
    path('student/<int:pk>/' , views.update_view.as_view())
]