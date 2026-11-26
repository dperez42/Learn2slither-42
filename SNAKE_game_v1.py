import numpy as np
import random
from collections import deque

class Stage:
    def __init__(self, width = 10, height = 10):
        self.state = [] # snake views
        self.width = width
        self.height = height
        self.red_apple = None
        self.green_apples = []
        self.snake = None
        self.grid = None
        self.direction = None
        self.reset(0)

    def reset(self, dire):
        """reset game """
        snake_head_x = np.random.randint(1, self.width - 2)
        snake_head_y = np.random.randint(1, self.height - 2)
        
        # generate snake body horizontal? in a queue
        self.snake = deque([(snake_head_x, snake_head_y)])
        for i in range(2):
            self.snake.append((snake_head_x, snake_head_y + i + 1))
        
        #generate new apples
        self.red_apple = self._generate_apple()
        self.green_apples = [self._generate_apple(), self._generate_apple()]

        self.game_over = False
        self.game_over_msg = ''
        self.iteration = 0
        self.direction = dire
        return self._get_state()

    def _update_grid(self):
        """Draw snake and apples in board 1 y 2  for snake, 3 for red apple and 4 for green"""
        self.grid = np.zeros((self.width, self.height))
        for pos in self.snake:
            self.grid[pos] = 2
        head = self.snake[0]
        self.grid[head[0], head[1]] = 1
        self.grid[self.red_apple] = 3
        for pos in self.green_apples:
            self.grid[pos] = 4
        
    def _update_state(self):
        # [up_wall, up_snake, up_red, up_green, down_wall, ....]
        self.state=[]
        #characters = ['O','H','S','R','G']
        characters = [0,1,2,3,4]
        head = self.snake[0]
        headX = head[0]
        headY= head[1]
        #print(headX, headY)
        # Vertical seeing
        self.state.append(headY+1)                # distance to wall up
        i = 0
        dist_snake = 10
        dist_green = 10
        dist_red = 10 
        while i <= headY:
            #print(self.grid[headX][i])
            if int(self.grid[headX][i]) == 2: # snake
                if dist_snake > (headY-i):
                    dist_snake = (headY-i)
            if int(self.grid[headX][i]) == 3: # red
                if dist_red > (headY-i):
                    dist_red =  (headY-i)
            if int(self.grid[headX][i]) == 4: # green
                if dist_green> (headY-i):
                    dist_green =  (headY-i)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)

        self.state.append(self.height-headY)    # distance to wall down
        dist_snake = 10
        dist_green = 10
        dist_red = 10         
        i = headY
        while i < self.height:
            if int(self.grid[headX][i]) == 2: # snake f
                if dist_snake > (i-headY):
                    dist_snake = (i-headY)
                    #print(i, headY, self.grid[headX][i], dist_snake)
            if int(self.grid[headX][i]) == 3: # red
                if dist_red > (i-headY):
                    dist_red =  (i-headY)
            if int(self.grid[headX][i]) == 4: # green
                if dist_green> (i-headY):
                    dist_green =  (i-headY)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)
        
        self.state.append(headX+1)                # distance to wall left
        dist_snake = 10
        dist_green = 10
        dist_red = 10 
        i = 0
        while i <= headX:
            #print(self.grid[headX][i])
            if int(self.grid[i][headY]) == 2: # snake
                if dist_snake > (headX-i):
                    dist_snake = (headX-i)
            if int(self.grid[i][headY]) == 3: # red
                if dist_snake > (headX-i):
                    dist_red =  (headX-i)
            if int(self.grid[i][headY]) == 4: # green
                if dist_green> (headX-i):
                    dist_green =  (headX-i)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)

        self.state.append(self.width-headX)    # distance to wall right
        dist_snake = 10
        dist_green = 10
        dist_red = 10 
        i = headX
        while i < self.width:
            #print(self.grid[headX][i])
            if int(self.grid[i][headY]) == 2: # snake
                if dist_snake > (i-headX):
                    dist_snake = (i-headX)
            if int(self.grid[i][headY]) == 3: # red
                if dist_snake > (i-headX):
                    dist_red =  (i-headX)
            if int(self.grid[i][headY]) == 4: # green
                if dist_green> (i-headX):
                    dist_green =  (i-headX)
            i += 1
        self.state.append(dist_snake)
        self.state.append(dist_red)
        self.state.append(dist_green)

    def _get_state(self):
        """get current game state"""
        self._update_grid()
        #self._update_state()
        return self.grid, self.game_over,self.game_over_msg,self.direction

    def _generate_apple(self):
        """generate a random position for an apple that is not in the snake, and not the same as the apples"""
        while True:
            pos = (random.randint(0, self.width-1), random.randint(0, self.height-1))
            # check if in snake
            if pos in self.snake:
                continue
            # check if in red apple position
            if self.red_apple and pos == self.red_apple:
                continue
            # check if in green apple position
            if self.green_apples and pos in self.green_apples:
                continue
            return pos

    def move(self, action, direc):
        """move snake only if not game over """
        mat = [
            (0,1,2,3),
            (2,3,1,0),
            (3,2,0,1)]
        n = mat[action][direc]
        msg1= ""
        if direc == 0:
            msg1 = 'arriba'
        elif direc == 1:
            msg1 = 'abajo'
        elif direc == 2:
            msg1 = 'izquierda'
        else: 
            msg1 = 'derecha'
        #print("direccion: ", msg1, "action", action, "n", n)
        direction = [(0, -1),(0, 1),(-1, 0),(1, 0)] #up, down, left, right
        dx, dy = direction[n]
        self.direction = n
        
        #print( "diec:", direction[direc], " action:", action, " move:", dx, dy)
        #1.- move snake head
        head = self.snake[0]
        new_head = (head[0] + dx, head[1] + dy)

        # Collision penalty with wall or snake body -> Add a game over penalty if so and return
        if new_head[0] < 0 or new_head[0] >= self.width or new_head[1] < 0 or new_head[1] >= self.height:
            self.game_over = True
            self.game_over_msg = 'Hit wall'
            return self._get_state()
        elif new_head in self.snake:
            self.game_over = True
            self.game_over_msg = 'Hit snake'
            return self._get_state()
        
        # Make the move
        self.snake.appendleft(new_head)
        #self._update_grid()                 # put new head if new apple create not in head
        # Check Apples
        if new_head in self.green_apples:
            # apple eat -> remove apple
            self.green_apples.remove(new_head)
            # create new apple green
            self.green_apples.append(self._generate_apple())
            # don´t make pop in snake 
        elif new_head == self.red_apple:
            # red apple eat & substract one segment from snake queue
            self.snake.pop()
            #self.snake.pop()
            # create new red apple
            self.red_apple = self._generate_apple()
            # check if len of snake is zero-> game over -> check by interpreter
            if len(self.snake)==1:
                self.game_over = True
                self.game_over_msg = 'Snake die'
                return self._get_state()
            self.snake.pop()
        else:
            # not eating -> just move
            self.snake.pop()
        return self._get_state()
    
    # Print in console game board
    def print(self):
        i = 0
        j = 0
        while i < self.height:
            j = 0
            while j < self.width:
                print(int(self.grid[j][i]),end="")
                j+=1
            print()
            i += 1
    
    def get_snake_len(self):
        return len(self.snake)
    
    def get_width(self):
        return self.width
    
    def get_height(self):
        return self.height