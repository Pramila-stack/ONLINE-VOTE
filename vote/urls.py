from django.urls import path

from vote import views

urlpatterns = [
    path("",views.PollListView.as_view(),name="poll-list"),
    path("poll-detail/<int:pk>/",views.PollDetailView.as_view(),name="poll-detail"),
    path('poll-results/<int:pk>/',views.PollResultsView.as_view(),name="poll-results"),
    path("poll-create/",views.PollCreateView.as_view(),name="poll-create")
    
]