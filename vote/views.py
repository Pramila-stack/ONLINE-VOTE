from django.shortcuts import render,get_object_or_404,redirect


from django.views.generic import ListView,FormView,DetailView,CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from vote.forms import OptionForm, PollForm, VoteForm
from vote.models import Option, Poll, Vote

# Create your views here.

class PollListView(ListView):
    model = Poll
    template_name = "poll_list.html"
    context_object_name = "polls"

    def get_queryset(self):
        return Poll.objects.all().order_by("-created_at")
    
class PollDetailView(LoginRequiredMixin,FormView):
    template_name = "poll_detail.html"
    form_class = VoteForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        self.poll = get_object_or_404(Poll,pk=self.kwargs['pk'])
        kwargs['poll'] = self.poll
        return kwargs
    
    def form_valid(self, form):
        option = form.cleaned_data['option']
        if not Vote.objects.filter(user=self.request.user,poll=self.poll).exists():
            Vote.objects.create(user=self.request.user,poll=self.poll,option=option)
            option.vote_count += 1
            option.save()
        return redirect("poll-results",pk=self.poll.pk)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['poll'] = self.poll
        context['voted'] = Vote.objects.filter(user=self.request.user,poll=self.poll).exists
        return context


class PollResultsView(LoginRequiredMixin,DetailView):
    model = Poll
    template_name = "poll_results.html"
    context_object_name = "poll"

class PollCreateView(LoginRequiredMixin,CreateView):
    model = Poll
    template_name = "create_poll.html"
    form_class = PollForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['option_form'] = OptionForm()
        return context

    def form_valid(self, form):
        poll = form.save(commit=False)
        poll.created_by = self.request.user
        poll.save()
        
        option_form = OptionForm(self.request.POST)

        if option_form.is_valid():
            for key,value in option_form.cleaned_data.items():
                if value:
                    Option.objects.create(poll=poll,option_text=value)
        return redirect("poll-list")



    








