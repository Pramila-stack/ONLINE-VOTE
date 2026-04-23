from django.urls import path

from vote import views

urlpatterns = [
    path("",views.PollListView.as_view(),name="poll-list"),
    path("poll-detail/<int:pk>/",views.PollDetailView.as_view(),name="poll-detail")
]