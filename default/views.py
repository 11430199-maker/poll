from django.shortcuts import render
from .models import Poll, Option
from django.views.generic import ListView, DetailView
# Create your views here.

def poll_list(req):
    polls = Poll.objects.all()
    return render(req, 'list.html', {'poll_list': polls, })

class PollList(ListView):
    model = Poll

class PollView(DetailView):
    model = Poll

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['option_list'] = Option.objects.filter(poll_id = self.kwargs['pk']
        return ctx


class PollVote(RedirectView):
    # redirect_

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['option_list'] = Option.objects.filter(poll_id = self.kwargs['pk']
        return ctx