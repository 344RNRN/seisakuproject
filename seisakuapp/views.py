from django.shortcuts import render

from django.utils.decorators import method_decorator

from django.contrib.auth.decorators import login_required

from django.views.generic.edit import CreateView

from django.urls import reverse_lazy
from .forms import StrategyForm
from .models import Strategy

from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic

from django.views.generic import ListView,DetailView,DeleteView

from django.shortcuts import get_object_or_404, redirect
from .models import Strategy, Like

from .models import Game

# Create your views here.
from django.views.generic.base import TemplateView

class IndexView(TemplateView):
    template_name='index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["games"] = Game.objects.all()
        return context
    
@method_decorator(login_required, name='dispatch')
class StrategyCreateView(CreateView):
    model = Strategy
    form_class = StrategyForm
    template_name = "strategy_form.html"
    success_url = reverse_lazy('seisakuapp:index')
    
    def form_valid(self, form):
        strategy = form.save(commit=False)
        strategy.user = self.request.user
        strategy.save()
        return super().form_valid(form)
    
@method_decorator(login_required, name='dispatch')
class MyStrategyListView(ListView):
    model = Strategy
    template_name = "strategy_mypage.html"
    context_object_name = "strategies"
    
    def get_queryset(self):
        return Strategy.objects.filter(user=self.request.user).order_by('-posted_at')

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')  # ログインページへ飛ばす
    template_name = 'signup.html'

class StrategyListView(ListView):
    model = Strategy
    template_name = "strategy_list.html"
    context_object_name = "strategies"
    ordering = ['-posted_at']
    

class StrategyDetailView(DetailView):
    model = Strategy
    template_name = "strategy_detail.html"
    context_object_name = "strategy"

class StrategyDeleteView(DeleteView):
    model=Strategy
    template_name='strategy_delete.html'
    success_url=reverse_lazy('seisakuapp:mypage')

def like_strategy(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    strategy = get_object_or_404(Strategy, pk=pk)

    like, created = Like.objects.get_or_create(
        strategy=strategy,
        user=request.user
    )
    if not created:
        like.delete()

    return redirect('seisakuapp:detail', pk=pk)


def index(request):
    games = Game.objects.all()
    return render(request, "index.html", {"games": games})


