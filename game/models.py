from django.db import models


class Game(models.Model):
   
    board_state = models.CharField(max_length=9, default='---------')
    
    current_player = models.CharField(max_length=1, default='X')
    
    status = models.CharField(max_length=10, default='Active') 
    
    def __str__(self):
        return f"Game ID {self.id} | Status: {self.status}"
