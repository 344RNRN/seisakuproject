from django.db import models
from django.contrib.auth.models import User

class Game(models.Model):
    name = models.CharField(verbose_name='ゲーム名',max_length=50)
    image = models.ImageField(upload_to="game_images/", null=True, blank=True)

    def __str__(self):
        return self.name


class Strategy(models.Model):
    user = models.ForeignKey(
        User,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
    )
    game = models.ForeignKey(
        Game,
        verbose_name='ゲーム名',
        on_delete=models.PROTECT
    )
    title = models.CharField(
        verbose_name='タイトル',
        max_length=200
    )
    image = models.ImageField(
        upload_to="strategy_images/",
        null=True, blank=True
    )
    content = models.TextField(
        verbose_name='攻略本文'
    )
    posted_at = models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True
    )

    def like_count(self):
        return self.likes.count()

class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    strategy = models.ForeignKey(
        Strategy,
        on_delete=models.CASCADE,
        related_name="likes"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('strategy', 'user')