"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Count the number of X's and O's on the board
    x_count = 0
    o_count = 0
    for row in board:
        for cell in row:
            if cell == X:
                x_count += 1
            elif cell == O:
                o_count += 1

    # X goes first If X's count equals O's, it's X's turn.
    # Otherwise, it's O's turn.
    if x_count == o_count:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions = set()
    
    # Iterate through all cells
    for i in range(3):
        for j in range(3):
            # If a cell is EMPTY, it's a possible move
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
                
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # Action is a tuple (i, j)
    i, j = action
    
    # Check if the action is valid
    if i < 0 or i > 2 or j < 0 or j > 2 or board[i][j] != EMPTY:
        raise ValueError("Invalid action")

    # Create a deep copy of the board to avoid modifying the original
    new_board = copy.deepcopy(board)
    
    # Apply the move for the current player
    current_player = player(board)
    new_board[i][j] = current_player
    
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Check horizontal wins
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != EMPTY:
            return board[i][0] 
    # Check vertical wins
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] != EMPTY:
            return board[0][j] 
        
    # Check diagonal wins
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        return board[0][0] 
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY:
        return board[0][2]
    # If no winner, return None
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # Game is over if there is a winner
    if winner(board) is not None:
        return True
        
    # Game is over if all cells are filled (tie)
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False # Game is still in progress
                
    # If no winner and no empty cells, it's a tie (game over)
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    # This function assumes it's only called on a terminal board
    win = winner(board)
    
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0 # This covers the tie case


# Helper functions for minimax
def max_value(board):
    """
    Calculates the max utility for the maximizing player (X)
    """
    if terminal(board):
        return utility(board)
        
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v

def min_value(board):
    """
    Calculates the min utility for the minimizing player (O)
    """
    if terminal(board):
        return utility(board)
        
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    # If the board is terminal, no move is possible
    if terminal(board):
        return None
        
    current_player = player(board)
    
    if current_player == X:
        # X is the maximizing player
        best_score = -math.inf
        best_move = None
        for action in actions(board):
            # For X, we want to find the action that leads to the highest
            # score returned by the minimizing player (O)
            score = min_value(result(board, action))
            if score > best_score:
                best_score = score
                best_move = action
        return best_move
        
    elif current_player == O:
        # O is the minimizing player
        best_score = math.inf
        best_move = None
        for action in actions(board):
            # For O, we want to find the action that leads to the lowest
            # score returned by the maximizing player (X)
            score = max_value(result(board, action))
            if score < best_score:
                best_score = score
                best_move = action
        return best_move