from django.urls import path
from .views import (
    LeadListView, LeadDetailView, LeadCreateView, LeadUpdateView, LeadDeleteView
)

urlpatterns = [
    path('', LeadListView.as_view(), name='lead-list'),
    path('lead/<int:pk>/', LeadDetailView.as_view(), name='lead-detail'),
    path('lead/create/', LeadCreateView.as_view(), name='lead-create'),
    path('lead/<int:pk>/update/', LeadUpdateView.as_view(), name='lead-update'),
    path('lead/<int:pk>/delete/', LeadDeleteView.as_view(), name='lead-delete'),
]
