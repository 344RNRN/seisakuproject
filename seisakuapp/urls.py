from django.urls import path
from . import views


app_name='seisakuapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    
    path('create/', views.StrategyCreateView.as_view(), name='create'),
    
    path('list/', views.StrategyListView.as_view(), name='list'),
    
    path('detail/<int:pk>/', views.StrategyDetailView.as_view(), name='detail'),
    
    path('mypage/', views.MyStrategyListView.as_view(), name='mypage'),
    
    path('strategy/<int:pk>/delete/', views.StrategyDeleteView.as_view(), name='strategy_delete'),
    
    path('strategy/<int:pk>/like/', views.like_strategy, name='like_strategy'),
    

]
