from django.shortcuts import render

from django.views.generic import ListView,FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from vote.models import Poll

# Create your views here.

class PollListView(ListView):
    model = Poll
    template_name = "poll_list.html"
    context_object_name = "polls"

    def get_queryset(self):
        return Poll.objects.all().order_by("-created_at")
    
class PollDetailView(LoginRequiredMixin,FormView):
    model = Poll
    template_name = "poll_detail.html"
    form_class = 











