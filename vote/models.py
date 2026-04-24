from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Poll(models.Model):
    question = models.CharField(max_length=255)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    end_at = models.DateTimeField()

    def __str__(self):
        return f"{self.question} - {self.end_at}"
    
class Option(models.Model):
    poll = models.ForeignKey(Poll,on_delete=models.CASCADE,related_name="options")
    option_text = models.CharField(max_length=255)
    vote_count = models.PositiveBigIntegerField(default=0)

    def __str__(self):
        return self.option_text

class Vote(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)    
    poll = models.ForeignKey(Poll,on_delete=models.CASCADE)
    option = models.ForeignKey(Option,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user.username} - {self.poll.question}'
    
    
