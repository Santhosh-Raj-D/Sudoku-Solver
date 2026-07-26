from django.urls import path
from .views import SolveView, GenerateView, SolveStepsView

urlpatterns = [
    path('solve/', SolveView.as_view(), name='solve'),
    path('generate/', GenerateView.as_view(), name='generate'),
    path('solve-steps/', SolveStepsView.as_view(), name='solve-steps'),
]