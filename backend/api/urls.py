from django.urls import path
from .views import SolveView, GenerateView

urlpatterns = [
    path('solve/', SolveView.as_view(), name='solve'),
    path('generate/', GenerateView.as_view(), name='generate'),
]