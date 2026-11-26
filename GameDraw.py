import pygame as pg
from config import CELL_SIZE
# Game colors from : https://www.color-hex.com/color-palette/61235


class GameDraw:

    def __init__(self, title, cell_size, grid_width, grid_height, type_game):
        # title: title of window
        # with:width of window
        # height: height of window
        # grid_width: number of cells horizontal
        # grid_height: number of cells vertical
        # type_game: type of layout -> 'ia': ia playing,
        # 'human': play and 'train': trainning
        print("hh", title, cell_size)
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.cell_size = cell_size
        self.type = type_game
        # init pygame
        pg.init()
        w = 10 + (grid_width) * (cell_size) + 150
        h = 10 + (grid_height + 3)* cell_size + 10 + 10
        print(w, h)
        self.screen = pg.display.set_mode((w, h))
        pg.display.set_caption(title)
        self.screen.fill(pg.Color((44, 124, 51)))

        # Clock to control frame rate
        self.clock = pg.time.Clock()
        self.font = pg.font.SysFont("arial", 10)
        pg.display.flip()
        # Clock to control frame rate

    def draw_game(self, board, modo, info, state):
        # Color background
        self.screen.fill(pg.Color((9, 224, 151)))
        # Show grid
        self.draw_grid(board)
        # Show state
        #self.draw_state_v1(state)
        # Show info
        #self.draw_info_v1(info)
        # self.draw_network()
        #self.draw_buttons()

        pg.display.flip()
        self.clock.tick(60)

    def draw_continue(self, board, modo, info, state):
        self.screen.fill(pg.Color((9, 224, 151)))
        self.draw_grid(board)
        self.draw_info_v1(info)
        self.msg_continue()
        pg.display.flip()
        self.clock.tick(60)

    def draw_button(self, x, y, width, height, text, is_hovered):
        """Draws a button with hover effect."""
        button_rect = pg.Rect(x, y, width, height)  # x, y, width, height
        color = (0, 90, 160)
        color_text = (255, 255, 255)
        rect_obj = pg.draw.rect(
            self.screen, color, button_rect, border_radius=8)
        pg.draw.rect(
            self.screen, (0, 0, 0), button_rect, 2, border_radius=8)  # Border
        # Render text
        font = pg.font.SysFont("arial", 10)  # Default font with size 24
        text_surface = font.render(text, True, color_text)
        text_rect = text_surface.get_rect(center=rect_obj.center)
        self.screen.blit(text_surface, text_rect)

    def draw_buttons(self):
        x = self.grid_width*CELL_SIZE+10+CELL_SIZE+6+10
        y = 70
        self.draw_button(x, y, 50, 50, 'pp', True)

    def draw_grid(self, board):
        for row in range(self.grid_height):
            for column in range(self.grid_width):
                if (row + column) % 2:
                    color = pg.Color((10, 189, 198))
                else:
                    color = pg.Color((9, 179, 188))
                if board[column][row] == 1:
                    color = pg.Color((165, 96, 8))
                if board[column][row] == 2:
                    color = pg.Color((226, 159, 94))
                if board[column][row] == 3:
                    color = pg.Color((195, 11, 78))
                if board[column][row] == 4:
                    color = pg.Color((2, 235, 107))
                pg.draw.rect(self.screen, color, pg.Rect(
                    column * CELL_SIZE + 10,
                    row * CELL_SIZE + 10,
                    CELL_SIZE, CELL_SIZE))

    def draw_state_v1(self, state):
        # print(state)

        characters = ['O', 'H', 'S', 'R', 'G']
        color_text = pg.Color((0, 0, 0))
        font = pg.font.SysFont(
            "arial", self.cell_size//2)  # Default font with size 24
        max_states = 16
        # Titles
        item = 0
        descrip = ['UP', 'DOWN', 'LEFT', 'RIGHT']     
        cont = 0
        while item < max_states/4:
            if (item) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((119, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                                10+item*4*self.cell_size,
                                20 + self.grid_height * self.cell_size,
                                self.cell_size*4, self.cell_size))
            text_surface = font.render(descrip[cont], True, color_text)
            self.screen.blit(text_surface,
                (10+item*4*self.cell_size+(4*self.cell_size//3),
                 20 + self.grid_height * self.cell_size + self.cell_size//3 ))
            item += 1
            cont += 1
        # States
        item = 0
        descrip = ['W', 'S', 'R', 'G']     
        cont = 0
        while item < max_states:
            if (item) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((9, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                    item * self.cell_size + 10,
                    20 + (self.grid_height + 1) * self.cell_size,
                    self.cell_size, self.cell_size))
            text_surface = font.render(
                descrip[cont], True, color_text)
            self.screen.blit(text_surface,
                (item * self.cell_size + 10 + self.cell_size//3,
                20 + (self.grid_height + 1) * self.cell_size + self.cell_size//3
                ))
            cont += 1
            if cont > 3:
                cont = 0
            item += 1
        item = 0
        while item < max_states:
            if (item) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((9, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                    item * self.cell_size + 10,
                    20 + (self.grid_height + 2) * self.cell_size,
                    self.cell_size, self.cell_size))
            text_surface = font.render(str(state[item]), True, color_text)
            self.screen.blit(text_surface, 
                (item * self.cell_size + 10 + 2, 
                 20 + (self.grid_height + 2) * self.cell_size + self.cell_size//3))
            item += 1

    def draw_state(self, state):
        characters = ['O', 'H', 'S', 'R', 'G']
        color_text = pg.Color((0, 0, 0))
        font = pg.font.SysFont("arial", CELL_SIZE//2)  # Default font with size 24
        cont = 1
        for row in range(self.grid_height):
            if (row) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((9, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                    self.grid_width * CELL_SIZE + 20,
                    row * CELL_SIZE + 10,
                    CELL_SIZE, CELL_SIZE))
            text_surface = font.render(characters[state[cont]], True, color_text)
            self.screen.blit(text_surface, (self.grid_width * CELL_SIZE + 20 + CELL_SIZE//3, row * CELL_SIZE + 10 + CELL_SIZE//3))
            cont += 1
        cont = cont + 2  # pass 2 x 'W'
        for column in range(self.grid_width):
            if (column) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((9, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                    column * CELL_SIZE + 10,
                    self.grid_height * CELL_SIZE + 20,
                    CELL_SIZE, CELL_SIZE))
            text_surface = font.render(characters[state[cont]], True, color_text)
            self.screen.blit(text_surface, (column * CELL_SIZE + 10 + CELL_SIZE//3, self.grid_height * CELL_SIZE + 20 + CELL_SIZE//3))
            cont += 1

    def draw_info_v1(self, info):
        color = (0, 0, 0)
        font = pg.font.SysFont("arial", 15)  # Default font with size 24
        x = 10 + self.grid_width * self.cell_size + 10
        y = 10
        for key in info:
            # print(f" {key}:{info[key]}")
            text_key = font.render(key, True, color)
            text_value = font.render(str(info[key]), True, color)
            self.screen.blit(text_key, (x, y))  # Position at (200, 200)
            self.screen.blit(text_value, (x + 75, y))  # Position at (200, 200)
            y += self.cell_size

    def msg_continue(self):
        fonts = pg.font.get_fonts()
        # for f in fonts:
        #    print(f)
        WHITE = (255, 255, 255)
        BLACK = (0, 0, 0)
        color = (0, 0, 0)
        pg.draw.rect(self.screen, BLACK, pg.Rect(
                    1 * CELL_SIZE + 10,
                    1 * CELL_SIZE + 10,
                    (self.grid_width-2)*CELL_SIZE, (self.grid_height-2)*CELL_SIZE))
        x = (3*CELL_SIZE)
        font = pg.font.SysFont("arial", 30)  # Default font with size 24
        text_game_over = font.render('GAME OVER', True, WHITE)
        text_surface = font.render('Try Again?', True, WHITE)
        text_try = font.render('Press Enter', True, WHITE)
        self.screen.blit(text_game_over, (x-CELL_SIZE, 50))  # Position at (200, 200)
        self.screen.blit(text_surface, (x, 100))  # Position at (200, 200)
        self.screen.blit(text_try, (x, 150))

    def draw_info(self, action, game_over, game_over_msg):
        fonts = pg.font.get_fonts()
        # for f in fonts:
        #    print(f)
        WHITE = (255, 255, 255)
        BLACK = (0, 0, 0)
        color = (0, 0, 0)
        x = self.grid_width*CELL_SIZE+10+CELL_SIZE+6+10
        font = pg.font.SysFont("arial", 10)  # Default font with size 24

        text_surface = font.render('Mode:', True, color)
        self.screen.blit(text_surface, (x, 10))  # Position at (200, 200)
        text_surface = font.render('Training', True, color)
        self.screen.blit(text_surface, (x+30, 10))  # Position at (200, 200)

        char_actions = ['down', 'up', 'right', 'left']
        status_text = char_actions[action]
        text_surface = font.render('Action:', True, color)
        self.screen.blit(text_surface, (x, 20))  # Position at (200, 200)
        text_surface = font.render(status_text, True, color)
        self.screen.blit(text_surface, (x+35, 20))  # Position at (200, 200)

        text_surface = font.render('Reward:', True, color)
        self.screen.blit(text_surface, (x, 30))  # Position at (200, 200)
        text_surface = font.render("rewar..", True, color)
        self.screen.blit(text_surface, (x+35, 30))  # Position at (200, 200)

        text_surface = font.render('Finish:', True, color)
        self.screen.blit(text_surface, (x, 40))  # Position at (200, 200)
        text_surface = font.render(str(game_over), True, color)
        self.screen.blit(text_surface, (x+35, 40))  # Position at (200, 200)

        text_surface = font.render('Cause:', True, color)
        self.screen.blit(text_surface, (x, 50))  # Position at (200, 200)
        text_surface = font.render(game_over_msg, True, color)
        self.screen.blit(text_surface, (x+35, 50))  # Position at (200, 200)

    def quit(self):
        pg.quit()
