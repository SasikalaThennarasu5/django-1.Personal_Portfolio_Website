from django.urls import path
from .views import ProjectListView, ProjectDetailView, contact_view

urlpatterns = [
    path('', ProjectListView.as_view(), name='home'),
    path('project/<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),
    path('contact/', contact_view, name='contact'),
]
