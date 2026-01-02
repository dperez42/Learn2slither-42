from config import MOVE_PENALTY, GREEN_APPLE_REWARD, RED_APPLE_PENALTY, GAME_OVER_PENALTY, APPROACH_PENALTY, APPROACH_GREEN_APPLE_REWARD, MOVE_AWAY_GREEN_APPLE_PENALTY, APPROACH_RED_APPLE_PENALTY,MOVE_AWAY_RED_APPLE_REWARD, GRID_WIDTH,GRID_HEIGHT 

class SNAKEInterpreter:
    """Interpreter of state and reward of SNAKE game.
    
    Args:

        `state_size`.Size of input state vector

        `hidden_size` .Size of hidden layers

        `action_size` .Number of possible actions
    """
    def __init__(self, game):
        self.state = []
        self.game = game

    def get_reward(self, action):
        """step the game forward"""
        direction = [(0, 1),(0, -1),(1, 0),(-1, 0)] #down, up, right, left
        dx, dy = direction[action]
        #print( "move:", dx, dy)

        #1.- move snake head
        head = self.game.snake[0]
        new_head = (head[0] + dx, head[1] + dy)
        
        #2.- Check if gameover
        #Reset reward
        reward = 0 
        #Add to reward a penalty for just do a move. MOVE_PENALTY
        reward = MOVE_PENALTY
        game_over = False
        game_over_msg = ''

        # Collision penalty with wall or snake body -> Add a game over penalty if so and return
        if new_head[0] < 0 or new_head[0] >= self.game.width or new_head[1] < 0 or new_head[1] >= self.game.height:
            reward += GAME_OVER_PENALTY
            game_over = True
            game_over_msg = 'Hit wall'
            return reward, game_over, game_over_msg
        elif new_head in self.game.snake:
            reward += GAME_OVER_PENALTY
            game_over = True
            game_over_msg = 'Hit snake'
            return reward, game_over, game_over_msg

        # Get a penalty for approaching snake body 
 
        # Get a reward or penalty for approaching green apple or red apple

        # Get a reward or penalty for eating an apple

        
        return reward, game_over, game_over_msg 