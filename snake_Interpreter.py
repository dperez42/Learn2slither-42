from config import (
    APPROACH_GREEN_PENALTY,
    APPROACH_GREEN_REWARD,
    APPROACH_WALL_REWARD,
    AWAY_WALL_PENALTY,
    GAME_OVER_PENALTY,
    GREEN_APPLE_REWARD,
    MOVE_PENALTY,
    RED_APPLE_PENALTY,
)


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

    def get_state(self):
        """
        Estado:
        [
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
        # 1: Not inminent danger farest wall.
        #    More space to move and discover an apple.
        # 2: inminent danger (wall o snake)

        # Identify great spaces until wall or snake
        # (1=dirección of far wall, 0=not)
        # (check also to body snake distance?)
        max_dist_wall = max(min(dist_up_wall, dist_up_snake), 
                            min(dist_down_wall, dist_down_snake),
                            min(dist_left_wall, dist_left_snake), 
                            min(dist_right_wall, dist_right_snake))
        far_up = 1 * int(min(dist_up_wall, dist_up_snake) == max_dist_wall)
        far_down = 1 * int(min(dist_down_wall, dist_down_snake) == max_dist_wall)
        far_left = 1 * int(min(dist_left_wall, dist_left_snake) == max_dist_wall)
        far_right = 1 * int(min(dist_right_wall, dist_right_snake) == max_dist_wall)

        # Peligros inmediatos: pared o serpiente a una casilla
        # (2=danger)
        danger_up = 2 * int(min(dist_up_wall, dist_up_snake) <= 1)
        danger_down = 2 * int(min(dist_down_wall, dist_down_snake) <= 1)
        danger_left = 2 * int(min(dist_left_wall, dist_left_snake) <= 1)
        danger_right = 2 * int(min(dist_right_wall, dist_right_snake) <= 1)

        
        # Get closer green apple
        distances = [dist_up_green, dist_down_green,
                     dist_left_green, dist_right_green]
        min_distance_green = min((x for x in distances if x > 0), default=None)

        self.state = [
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

        return self.state

    def get_reward(self, action, state, direc):
        # STATE
        # [ up_wall, up_snake, up_red, up_green, down_wall, ....]
        # [ up, down, left, right]
        """step the game forward and see what happend"""
        mat = [
                (0, 1, 2, 3),
                (2, 3, 1, 0),
                (3, 2, 0, 1)]
        n = mat[action][direc]
        direction = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
        dx, dy = direction[n]
        print("getting rewards, dir:", direc, action, state)
        # 1.- move snake head
        head = self.game.snake[0]
        new_head = (head[0] + dx, head[1] + dy)
        # print("new head",new_head)

        # Add to reward a penalty for just do a move. MOVE_PENALTY
        reward = MOVE_PENALTY

        # 2.- Check if gameover
        # Collision penalty with wall or snake body
        # -> Add a game over penalty if so and return
        if (
            new_head[0] < 0 or new_head[0] >= self.game.width
            or new_head[1] < 0 or new_head[1] >= self.game.height
        ):
            reward += GAME_OVER_PENALTY
            return reward
        elif new_head in self.game.snake:
            reward += GAME_OVER_PENALTY
            return reward

        # 3.- Check Approachs
        # Get a reward or penalty if choosing approach
        # or not to the nearest wall
        if state[0] == 1:
            if (
                (dict == 0 and action == 0) 
                or (dict == 2 and action == 2)
                or (dict == 3 and action == 1)
            ):
                print("reward space")
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[1] == 1:
            if (
                (dict == 1 and action == 0) 
                or (dict == 2 and action == 1)
                or (dict == 3 and action == 2)
            ):
                print("reward space")
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[2] == 1:
            if (
                (dict == 2 and action == 0) 
                or (dict == 0 and action == 1)
                or (dict == 1 and action == 2)
            ):
                print("reward space")
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY
        if state[3] == 1:
            if (
                (dict == 3 and action == 0) 
                or (dict == 0 and action == 2)
                or (dict == 1 and action == 1)
            ):
                print("reward space")
                reward += APPROACH_WALL_REWARD
            else:
                reward += AWAY_WALL_PENALTY

        # Get a reward or penalty if choosing approach or not to a green apple
        if state[4] == 1:
            if dict == 0 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[5] == 1:
            if dict == 1 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[6] == 1:
            if dict == 2 and action == 0:
                reward += APPROACH_GREEN_REWARD
            else:
                reward += APPROACH_GREEN_PENALTY
        if state[7] == 1:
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
