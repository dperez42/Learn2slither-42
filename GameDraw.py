import pygame as pg
from config import CELL_SIZE, STATE_SIZE
# Game colors from : https://www.color-hex.com/color-palette/61235
import sys


class GameDraw:

    def __init__(self, title, cell_size, grid_width, grid_height, type_game):
        # title: title of window
        # with:width of window
        # height: height of window
        # grid_width: number of cells horizontal
        # grid_height: number of cells vertical
        # type_game: type of layout -> 'ia': ia playing,
        # 'human': play and 'train': trainning
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.cell_size = cell_size
        self.type = type_game
        # init pygame
        pg.init()
        self.w = max(10 + grid_width * cell_size + 3 * cell_size + 10,
                     10 + STATE_SIZE * cell_size + 10)
        self.h = max(10 + grid_height * cell_size + 10 + 3 * (cell_size) + 10,
                     10 + 7*cell_size + 10 + 3 * cell_size + 10)
        # Add to make window  ,pg.SCALED | pg.RESIZABLE)
        self.screen = pg.display.set_mode((self.w, self.h))
        pg.display.set_caption(title)
        self.screen.fill(pg.Color((44, 124, 51)))

        # Clock to control frame rate
        self.clock = pg.time.Clock()
        self.font = pg.font.SysFont("arial", self.cell_size//3)
        # Welcome screen
        self.BG_COLOR = (25, 25, 40)
        self.TITLE_COLOR = (255, 215, 0)
        self.TEXT_COLOR = (230, 230, 230)
        self.ACTION_COLOR = (100, 255, 150)
        self.title_font = pg.font.SysFont("arial", 64, bold=True)
        self.text_font = pg.font.SysFont("arial", 28)
        self.action_font = pg.font.SysFont("arial", 32, bold=True)
        pg.display.flip()

    def draw_centered_text(self, text, font, color, y_offset):
        """Helper function to render and center text horizontally."""
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(self.w // 2, y_offset))
        self.screen.blit(surface, rect)

    def wait_for_key(self):
        # Clear old events so accidental prior keypresses
        # don't trigger immediately
        pg.event.clear()
        while True:
            # Pauses the program until a new event happens
            event = pg.event.wait()
            # Always allow the user to close the window
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            # Return the key that was pressed
            elif event.type == pg.KEYDOWN:
                return event.key

    def draw_game(self, board, modo, info, state):
        # Color background
        self.screen.fill(pg.Color((9, 224, 151)))
        # Show grid
        self.draw_grid(board)
        # Show state
        self.draw_state_v1(state)
        # Show info
        self.draw_info_v1(info)
        # self.draw_network()
        # self.draw_buttons()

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
        color_text = pg.Color((0, 0, 0))
        max_states = 13
        # Titles
        nb_titles = 3
        item = 0
        descrip = ['OBSTACLE', 'GREEN APPLE', 'RED APPLE']
        while item < nb_titles:
            if (item) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((119, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                                10+self.cell_size+item*4*self.cell_size,
                                20 + self.grid_height * self.cell_size,
                                self.cell_size*4, self.cell_size))
            text_surface = self.font.render(descrip[item], True, color_text)
            self.screen.blit(text_surface,
                             (10 + self.cell_size + (item) * 4 * self.cell_size
                              + (4 * self.cell_size // 4),
                              20 + self.grid_height * self.cell_size
                              + self.cell_size//3))
            item += 1
        # States
        item = 0
        descrip = ['DIR', 'UPSIDE', 'DOWN', 'LEFT', 'RIGHT',
                   'UPSIDE', 'DOWN', 'LEFT', 'RIGHT',
                   'UPSIDE', 'DOWN', 'LEFT', 'RIGHT']
        while item < max_states:
            if (item) % 2:
                color = pg.Color((10, 189, 198))
            else:
                color = pg.Color((9, 179, 188))
            pg.draw.rect(self.screen, color, pg.Rect(
                    item * self.cell_size + 10,
                    20 + (self.grid_height + 1) * self.cell_size,
                    self.cell_size, self.cell_size))
            text_surface = self.font.render(
                descrip[item], True, color_text)
            self.screen.blit(text_surface,
                             (item * self.cell_size + self.cell_size//4,
                              20 + (self.grid_height + 1) * self.cell_size
                              + self.cell_size//3
                              ))
            item += 1
        # Values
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
            text_surface = self.font.render(str(state[item]), True, color_text)
            self.screen.blit(text_surface,
                             (item * self.cell_size + self.cell_size//2,
                              20 + (self.grid_height + 2) * self.cell_size
                              + self.cell_size//4
                              ))
            item += 1

    def draw_info_v1(self, info):
        color = (0, 0, 0)
        x = 10 + self.grid_width * self.cell_size + 10
        y = 10
        for key in info:
            # print(f" {key}:{info[key]}")
            text_key = self.font.render(key, True, color)
            text_value = self.font.render(str(info[key]), True, color)
            self.screen.blit(text_key, (x, y))
            self.screen.blit(text_value,
                             (x + 2 * self.cell_size + self.cell_size//3, y))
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
                    (self.grid_width-2)*CELL_SIZE,
                    (self.grid_height-2)*CELL_SIZE))
        x = (3*CELL_SIZE)
        font = pg.font.SysFont("arial", 30)  # Default font with size 24
        text_game_over = font.render('GAME OVER', True, WHITE)
        text_surface = font.render('Try Again?', True, WHITE)
        text_try = font.render('Press Enter', True, WHITE)
        self.screen.blit(text_game_over, (x-CELL_SIZE, 50))
        self.screen.blit(text_surface, (x, 100))
        self.screen.blit(text_try, (x, 150))

    def draw_info(self, action, game_over, game_over_msg):
        fonts = pg.font.get_fonts()
        # for f in fonts:
        #    print(f)
        WHITE = (255, 255, 255)
        BLACK = (0, 0, 0)
        color = (0, 0, 0)
        x = self.grid_width * CELL_SIZE + 10 + CELL_SIZE + 6 + 10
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

    def show_welcome_screen(self):
        pg.event.clear()  # Prevent accidental early keypresses
        waiting = True

        while waiting:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                # Check for the specific action key (e.g., SPACE or RETURN)
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        pg.quit()
                        sys.exit()
                    if event.key == pg.K_SPACE:
                        waiting = False
            # Draw background
            self.screen.fill(self.BG_COLOR)
            # Draw Title, Instructions, and Action Key Prompt
            self.draw_centered_text("LEARN2SLITHER",
                                    self.title_font, self.TITLE_COLOR, 140)
            self.draw_centered_text("Use A or LEFT arrow to turn left.",
                                    self.text_font, self.TEXT_COLOR, 260)
            self.draw_centered_text("Use D or RIGHT arrow to turn right.",
                                    self.text_font, self.TEXT_COLOR, 310)
            self.draw_centered_text("Avoid red apples.",
                                    self.text_font, self.TEXT_COLOR, 370)
            self.draw_centered_text("Press [SPACE] to Start",
                                    self.action_font, self.ACTION_COLOR, 450)
            pg.display.flip()
            self.clock.tick(60)

    def show_try_again_screen(self):
        pg.event.clear()  # Prevent accidental early keypresses
        waiting = True

        while waiting:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                # Check for the specific action key (e.g., SPACE or RETURN)
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        pg.quit()
                        sys.exit()
                    if event.key == pg.K_SPACE:
                        waiting = False
                        return True
            # Draw background
            self.screen.fill(self.BG_COLOR)
            # Draw Title, Instructions, and Action Key Prompt
            self.draw_centered_text("LEARN2SLITHER",
                                    self.title_font, self.TITLE_COLOR, 140)
            self.draw_centered_text("TRY AGAIN",
                                    self.text_font, self.TEXT_COLOR, 260)
            self.draw_centered_text("Use D or RIGHT arrow to turn right.",
                                    self.text_font, self.TEXT_COLOR, 310)
            self.draw_centered_text("Press [ESC] o close window to Exit",
                                    self.action_font, self.ACTION_COLOR, 370)
            self.draw_centered_text(
                "Press [SPACE] to Start",
                self.action_font, self.ACTION_COLOR, 450
            )

            pg.display.flip()
            self.clock.tick(60)

    def quit(self):
        pg.quit()
