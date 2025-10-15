from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404
from .models import Game

def check_win(board_str):
    """Checks for a win based on the 9-char board string."""
    board = [board_str[i:i+3] for i in range(0, 9, 3)]
    
    
    win_patterns = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  
        (0, 4, 8), (2, 4, 6)             
    ]
    
    for pattern in win_patterns:
        s = board_str[pattern[0]]
        if s != '-' and s == board_str[pattern[1]] and s == board_str[pattern[2]]:
            return s  
            
    
    if '-' not in board_str:
        return 'Draw'
        
    return None 

def game_view(request, game_id=None):
    
    if game_id is None:
       
        game = Game.objects.create()
        return redirect('game_view', game_id=game.id)
        
    game = get_object_or_404(Game, id=game_id)
    
    message = f"It's Player {game.current_player}'s turn."
    
    if game.status != 'Active':
        message = f"Game Over! Status: {game.status}"
    
    if request.method == 'POST' and game.status == 'Active':
    
        try:
            position = int(request.POST.get('position')) 
        except (TypeError, ValueError):
            position = -1
            
        board_list = list(game.board_state)
        
        
        if 0 <= position < 9 and board_list[position] == '-':
            
            board_list[position] = game.current_player
            game.board_state = "".join(board_list)
            
            result = check_win(game.board_state)
            
            if result:
                game.status = result
                if result == 'Draw':
                    message = " It's a draw! "
                else:
                    message = f" Player {result} wins! "
            else:
                
                game.current_player = 'O' if game.current_player == 'X' else 'X'
                message = f"It's Player {game.current_player}'s turn."

            game.save()
            return redirect('game_view', game_id=game.id) 

    board_display = [game.board_state[i:i+3] for i in range(0, 9, 3)]
    
    context = {
        'game': game,
        'board': board_display,
        'message': message,
        'positions': list(range(9)),
        'board_range': range(3)
    }
    
    return render(request, 'tictactoe.html', context)

def new_game(request):
    """Creates a new game and redirects to its view."""
    game = Game.objects.create()
    return redirect('game_view', game_id=game.id)
