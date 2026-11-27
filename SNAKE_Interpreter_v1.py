import math
from config import MOVE_PENALTY, GREEN_APPLE_REWARD, RED_APPLE_PENALTY, GAME_OVER_PENALTY, APPROACH_WALL_REWARD, AWAY_WALL_PENALTY, APPROACH_GREEN_REWARD, APPROACH_GREEN_PENALTY,ACTION_SIZE 

class SNAKEInterpreter:
    """Interpreter of state and reward of SNAKE game.
    
    Args:
        `state_size`.Size of input state vector
    """
    def __init__(self, game):
        self.state = []
        self.game = game
        self.max_width = game.get_width()
        self.max_height = game.get_height()

    def get_state_old(self):
        # [up_wall, up_snake, up_red, up_green, down_wall,          ....]
        # [----------up-----------------------, ------ down ----, left, right]
        self.state=[]
        #characters = ['O','H','S','R','G']
        characters = [0,1,2,3,4]
        head = self.game.snake[0]
        headX = head[0]
        headY = head[1]

        not_in_line = 1000   #para que el mismo modelo 10x10 valga para otros restriccion de 1000x1000
        
        # Vertical seeing
        # UP
        self.state.append(headY+1)                # distance to wall up
        i = 0
        dist_snake = not_in_line
        dist_green = not_in_line
        dist_red = not_in_line
        while i <= headY:
            #print(self.grid[headX][i])
            if int(self.game.grid[headX][i]) == 2: # snake
                if dist_snake > (headY-i):
                    dist_snake = (headY-i) 
                break
            if int(self.game.grid[headX][i]) == 3: # red
                if dist_red > (headY-i):
                    dist_red =  (headY-i) 
                break
            if int(self.game.grid[headX][i]) == 4: # green
                if dist_green> (headY-i):
                    dist_green = (headY-i)
                break
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)
        # DOWN
        self.state.append(self.game.height-headY)    # distance to wall down
        dist_snake = not_in_line
        dist_green = not_in_line
        dist_red = not_in_line
        i = headY
        while i < self.game.height:
            if int(self.game.grid[headX][i]) == 2: # snake f
                if dist_snake > (i-headY):
                    dist_snake = (i-headY)
                    #print(i, headY, self.grid[headX][i], dist_snake)
            if int(self.game.grid[headX][i]) == 3: # red
                if dist_red > (i-headY):
                    dist_red =  (i-headY)
            if int(self.game.grid[headX][i]) == 4: # green
                if dist_green> (i-headY):
                    dist_green =  (i-headY)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)
        
        # horizontal seeing
        # LEFT
        self.state.append(headX+1)                # distance to wall left
        dist_snake = not_in_line
        dist_green = not_in_line
        dist_red = not_in_line 
        i = 0
        while i <= headX:
            #print(self.grid[headX][i])
            if int(self.game.grid[i][headY]) == 2: # snake
                if dist_snake > (headX-i):
                    dist_snake = (headX-i)
            if int(self.game.grid[i][headY]) == 3: # red
                if dist_snake > (headX-i):
                    dist_red =  (headX-i)
            if int(self.game.grid[i][headY]) == 4: # green
                if dist_green> (headX-i):
                    dist_green =  (headX-i)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)

        #RIGHT
        self.state.append(self.game.width-headX)    # distance to wall right
        dist_snake = not_in_line
        dist_green = not_in_line
        dist_red = not_in_line
        i = headX
        while i < self.game.width:
            #print(self.grid[headX][i])
            if int(self.game.grid[i][headY]) == 2: # snake
                if dist_snake > (i-headX):
                    dist_snake = (i-headX)
            if int(self.game.grid[i][headY]) == 3: # red
                if dist_snake > (i-headX):
                    dist_red =  (i-headX)
            if int(self.game.grid[i][headY]) == 4: # green
                if dist_green> (i-headX):
                    dist_green =  (i-headX)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)
        
        
        G = False
        if G :
            i = 0
            while i < len(self.state):
                if i < 8:
                    self.state[i]=not_in_line if self.state[i] == not_in_line else math.ceil(self.state[i] *(10/self.max_height))  # vertical
                else:
                    self.state[i]=not_in_line if self.state[i] == not_in_line else math.ceil(self.state[i] *(10/self.max_width)) # horizontal
                i += 1
        print("rr")
        print(self.state)
        # symply state
        # 4 choque (0-1) + 1 action(0-3) + 4 manzana verde (0-1) + 4 manzana roja (0-1)
        # peligro absoluto choque inmediato con gusano o pared
        simply_state = []
        hit_up = 0
        dist_up = min(self.state[0],self.state[1])
        if (dist_up <= 1):  # wall o snake a 1 casilla
            hit_up = 2
        elif (dist_up <= 3):
            hit_up = 1
        else:
            hit_up = 0
        hit_down = 0
        dist_down = min(self.state[4],self.state[5])
        if (dist_down <= 1):  # wall o snake a 1 casilla danger
            hit_down = 2
        elif (dist_down <= 3):  # near
            hit_down = 1
        else:
            hit_down = 0        # far
        hit_left = 0
        dist_left = min(self.state[8],self.state[9])
        if (dist_left <= 1):  # wall o snake a 1 casilla danger
            hit_left = 2
        elif (dist_left <= 3):  # near
            hit_left = 1
        else:
            hit_left = 0        # far
        hit_right = 0
        dist_right = min(self.state[12],self.state[13])
        if (dist_right <= 1):  # wall o snake a 1 casilla danger
            hit_right = 2
        elif (dist_left <= 3):  # near
            hit_right = 1
        else:
            hit_right = 0        # far
        simply_state.append(hit_up)
        simply_state.append(hit_down)
        simply_state.append(hit_left)
        simply_state.append(hit_right)

        # posicion manzana verde -> 0 no se ve, 1 se ve
        up_green = 0
        down_green = 0
        left_green = 0
        right_green = 0
        if (self.state[2]<1000):  # manzana verde a la vista
            up_green = 1
        if (self.state[6]<1000):  # manzana verde a la vista
            down_green = 1
        if (self.state[10]<1000):  # manzana verde a la vista
            left_green = 1
        if (self.state[14]<1000):  # manzana verde a la vista
            right_green = 1
        simply_state.append(up_green)
        simply_state.append(down_green)
        simply_state.append(left_green)
        simply_state.append(right_green)
        # posicion manzana verde -> 0 no se ve, 1 se ve
        up_red = 0
        down_red = 0
        left_red = 0
        right_red = 0
        if (self.state[3] <= 1):  # manzana roja muy cerca
            up_red = 1
        if (self.state[7] <= 1):  # manzana verde a la vista
            down_red = 1
        if (self.state[11] <= 1):  # manzana verde a la vista
            left_red = 1
        if (self.state[15] <= 1):  # manzana verde a la vista
            right_red = 1
        simply_state.append(up_red)
        simply_state.append(down_red)
        simply_state.append(left_red)
        simply_state.append(right_red)
              

        self.game.print()
        print(self.state)
        print(simply_state)
        return self.state

    def normalize_distance(d1, d2):
        distance = min(d1, d2)
        if distance <= 1:
            return 3    # danger
        elif distance <= 2:
            return 2    # very close
        elif distance <= 4:
            return 1    # close
        return 0        # far

    def get_state(self, direc):
        """
        Estado:
        [
            direccion,
            danger_up, danger_down, danger_left, danger_right,
            green_up, green_down, green_left, green_right,
            red_up, red_down, red_left, red_right
        ]
        """

        self.state = []

        head_x, head_y = self.game.snake[0]

        # Walls.
        # Se asume que las coordenadas válidas son:
        # x: 0 ... width - 1
        # y: 0 ... height - 1
        dist_up_wall = head_y + 1
        dist_down_wall = self.game.height - head_y
        dist_left_wall = head_x + 1
        dist_right_wall = self.game.width - head_x

        # Snake Body.
        # Default values: distance bigger than board
        dist_up_snake = self.game.height + 1
        dist_down_snake = self.game.height + 1
        dist_left_snake = self.game.width + 1
        dist_right_snake = self.game.width + 1

        # Apples.
        # Default: No seeing apples
        dist_up_green = 0
        dist_down_green = 0
        dist_left_green = 0
        dist_right_green = 0
        dist_up_red = 0
        dist_down_red = 0
        dist_left_red = 0
        dist_right_red = 0

        # UP: desde la casilla superior hacia la pared
        for y in range(head_y - 1, -1, -1):
            value = int(self.game.grid[head_x][y])
            distance = head_y - y
            if value == 2 and dist_up_snake == self.game.height + 1:
                dist_up_snake = distance
            elif value == 3 and dist_up_red == 0:
                dist_up_red = distance
            elif value == 4 and dist_up_green == 0:
                dist_up_green = distance

        # DOWN: se excluye la posición de la cabeza
        for y in range(head_y + 1, self.game.height):
            value = int(self.game.grid[head_x][y])
            distance = y - head_y
            if value == 2 and dist_down_snake == self.game.height + 1:
                dist_down_snake = distance
            elif value == 3 and dist_down_red == 0:
                dist_down_red = distance
            elif value == 4 and dist_down_green == 0:
                dist_down_green = distance

        # LEFT: desde la casilla izquierda hacia la pared
        for x in range(head_x - 1, -1, -1):
            value = int(self.game.grid[x][head_y])
            distance = head_x - x
            if value == 2 and dist_left_snake == self.game.width + 1:
                dist_left_snake = distance
            elif value == 3 and dist_left_red == 0:
                dist_left_red = distance
            elif value == 4 and dist_left_green == 0:
                dist_left_green = distance

        # RIGHT: se excluye la posición de la cabeza
        for x in range(head_x + 1, self.game.width):
            value = int(self.game.grid[x][head_y])
            distance = x - head_x
            if value == 2 and dist_right_snake == self.game.width + 1:
                dist_right_snake = distance
            elif value == 3 and dist_right_red == 0:
                dist_right_red = distance
            elif value == 4 and dist_right_green == 0:
                dist_right_green = distance

        # 0: Not inminent danger (default).
        # 1: Not inminent danger farest wall. More space to move and discover apple.
        # 2: inminent danger (wall o snake)

        # Identify farest wall and put 1
        # (1=dirección of far wall, 0=not)
        # (check also to body snake distance?)
        # min_dist_wall = min( dist_up_wall, dist_down_wall, dist_left_wall, dist_right_wall)
        max_dist_wall = max( dist_up_wall, dist_down_wall, dist_left_wall, dist_right_wall)
        far_up = 1 * int(dist_up_wall == max_dist_wall)
        far_down = 1 * int(dist_down_wall == max_dist_wall)
        far_left = 1 * int(dist_right_wall == max_dist_wall)
        far_right = 1 * int(dist_left_wall == max_dist_wall)

        # Peligros inmediatos: pared o serpiente a una casilla 
        # (2=danger)
        danger_up = 2 * int( min(dist_up_wall, dist_up_snake) <= 1)
        danger_down = 2 * int( min(dist_down_wall, dist_down_snake) <= 1)
        danger_left = 2 * int( min(dist_left_wall, dist_left_snake) <= 1)
        danger_right = 2 * int( min(dist_right_wall, dist_right_snake) <= 1)

        # Get closer green apple
        distances = [dist_up_green, dist_down_green, dist_left_green, dist_right_green]
        min_distance_green = min((x for x in distances if x > 0), default=None)

        self.state = [
            # Direction
            int(direc),
            # Distance to wall or 
            int(max(danger_up, far_up)),
            int(max(danger_down, far_down)),
            int(max(danger_left, far_left)),
            int(max(danger_right, far_right)),

            int(dist_up_green == min_distance_green),
            int(dist_down_green == min_distance_green),
            int(dist_left_green == min_distance_green),
            int(dist_right_green == min_distance_green),

            int(dist_up_red == 1),
            int(dist_down_red == 1),
            int(dist_left_red == 1),
            int(dist_right_red == 1),
        ]

        #self.game.print()
        #print()
        #print("Snake distances:",dist_up_snake,dist_down_snake,dist_left_snake,dist_right_snake,)
        #print("Wall distances:",dist_up_wall,dist_down_wall,dist_left_wall,dist_right_wall,)
        #print("Red Apple distances:",dist_up_red,dist_down_red,dist_left_red,dist_right_red,
        #      "-",int(dist_up_red == 1),int(dist_down_red ==1),int(dist_left_red==1),int(dist_right_red==1),)
        #print("State:", self.state)

        return self.state

    def get_reward(self, action, state, direc):
        # STATE
        # [ up_wall, up_snake, up_red, up_green, down_wall, ....]
        # [ up, down, left, right]
        
        """step the game forward and see what happend"""
        enable_wall = False # enable penalty for approaching a wall.
        mat = [
                (0,1,2,3),
                (2,3,1,0),
                (3,2,0,1)]
        n = mat[action][direc]
        direction = [(0, -1),(0, 1),(-1, 0),(1, 0)] #up, down, left, right
        dx, dy = direction[n]
        
        # 1.- move snake head
        head = self.game.snake[0]
        new_head = (head[0] + dx, head[1] + dy)
        # print("new head",new_head)
        
        # Add to reward a penalty for just do a move. MOVE_PENALTY
        reward = MOVE_PENALTY
        
        # 2.- Check if gameover
        # Collision penalty with wall or snake body -> Add a game over penalty if so and return
        if new_head[0] < 0 or new_head[0] >= self.game.width or new_head[1] < 0 or new_head[1] >= self.game.height:
            reward += GAME_OVER_PENALTY
            return reward
        elif new_head in self.game.snake:
            reward += GAME_OVER_PENALTY
            return reward

        # 3.- Check Approachs
        # Get a reward or penalty if choosing approach or not to the nearest wall 
        if state[1]==1:
            if dict == 0 and action == 0:
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[2]==1:
            if dict == 1 and action == 0:
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[3]==1:
            if dict == 2 and action == 0:
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[4]==1:
            if dict == 3 and action == 0:
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        
        # Get a reward or penalty if choosing approach or not to a green apple
        if state[5]==1:
            if dict == 0 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[6]==1:
            if dict == 1 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[7]==1:
            if dict == 2 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[8]==1:
            if dict == 3 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY

        # 4. Check eating apples
        # Get a reward or penalty for eating an green apple
        if new_head in self.game.green_apples:
            # green apple eat add reward
            reward += GREEN_APPLE_REWARD
            # reward += self.game.get_snake_len() * 0.5 # 
        # Get a reward or penalty for eating an red apple
        elif new_head == self.game.red_apple:
            # red apple eat add penalty 
            reward += RED_APPLE_PENALTY
            # Add more penalty if no lenght enought to avoid game over
            if self.game.get_snake_len() == 1:
                reward += GAME_OVER_PENALTY 
        return reward