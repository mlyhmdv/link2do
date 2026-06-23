from django.urls import path

from .views import AnalyzeOpportunityView, OpportunityDetailView, OpportunityListCreateView

urlpatterns = [
    path('opportunities/', OpportunityListCreateView.as_view(), name='opportunity-list'),
    path('opportunities/analyze/', AnalyzeOpportunityView.as_view(), name='opportunity-analyze'),
    path('opportunities/<int:pk>/', OpportunityDetailView.as_view(), name='opportunity-detail'),
]
