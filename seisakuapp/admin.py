from django.contrib import admin

from .models import Game,Strategy
# Register your models here.

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('name', 'image')
    fields = ('name', 'image')

@admin.register(Strategy)
class StrategyAdmin(admin.ModelAdmin):
    list_display = ('title', 'game', 'user', 'posted_at')