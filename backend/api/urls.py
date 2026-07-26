from django.urls import path
from .views import SolveView, GenerateView, SolveStepsView
from .views import CandidatesView

urlpatterns = [
    path('solve/', SolveView.as_view(), name='solve'),
    path('generate/', GenerateView.as_view(), name='generate'),
    path('solve-steps/', SolveStepsView.as_view(), name='solve-steps'),
    path('candidates/', CandidatesView.as_view(), name='candidates'),
]