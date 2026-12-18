from django.shortcuts import render
from .models import Poll, Option
from django.views.generic import ListView, DetailView, RedirectView, CreateView, UpdateView, DeleteView
#from django.view.generic import *
from django.urls import 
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
        ctx['option_list'] = Option.objects.filter(poll_id = self.kwargs['pk'])
        return ctx


class PollVote(RedirectView):
    # redirect_

    def get_context_data(self, **kwargs):
        #ctx = super().get_context_data(**kwargs)
        #ctx['option_list'] = Option.objects.filter(poll_id = self.kwargs['pk']
        #return ctx
        return reverse_lazy('pv', kwargs={'pk': option.poll_id})

class PollCreate(CreateView):
    model = Poll
    fields = '__all__'
    # fields = ['subject', 'desc']
    # success_url = reverse_lazy('pl')

    def get_success_url(self):
        return reverse_lazy('pv', kwargs={'pk': self.object.id})
    

    class PollEdit(UpdateView):
        model = Poll
        fields = '__all__'

        def get_success_url(self):
            return reverse_lazy('pv', kwargs={'pk': self.object.id})
class PollDelete(PollView):
    model = Poll
    success_url = reverse_lazy('pl')

class OptionCreate(CreateView):
    model = Option
    fields = ['title']

    def get_success_url(self):
        return reverse('pv', kwargs={'pk': self.object.poll_id})
    
    def get_vaild(self, form):
        form.instance.poll_id = self.kmargs['pk']
        return super().form_vaild(form)

class OptionEdit(UpdateView):
    model = Option
    fields = ['title']
    pk_url_kwarg = 'oid'

    def get_success_url(self):
        return reverse('pv', kwargs={'pk': self.object.poll_id})

    class OptionDelete(DeleteView):
        model = Option

        def get_success_url(self):
                return reverse('pv', kwargs={'pk': self.object.poll_id})