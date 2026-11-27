from QTABLE_Agent import QTABLEAgent
from config import CELL_SIZE, STATE_SIZE, ACTION_SIZE, GRID_WIDTH, GRID_HEIGHT
from random import randint
from SNAKE_game_v1 import Stage
from SNAKE_Interpreter_v1 import SNAKEInterpreter
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from GameDraw import GameDraw
import time
import pygame as pg
import argparse


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("-se", "--sessions",
                        type=int, default=10,
                        help="Number of sessions to run.")
    parser.add_argument("-v", "--visual",
                        type=str, choices=("on", "off"), default="off",
                        help="Enable or disable game GUI. Default 'on'.")
    parser.add_argument("-l", "--load",
                        type=str, default="model",
                        help="Filename to load/save model.")
    parser.add_argument("-m", "--modo",
                        type=str, choices=("human", "ia", "train"), default="human",
                        help="Enable human play, ia or training mode.")
    parser.add_argument("-step-by-step",
                        action="store_true",
                        help="Enable step-by-step mode.")
    parser.add_argument("-w", "--width",
                        type=int, default=10,
                        help="GRID_WIDTH.")
    parser.add_argument("-he", "--height",
                        type=int, default=10,
                        help="GRID_HEIGHT.")
    return parser.parse_args()


def main():
    # parsing
    args = None
    try:
        # get arguments p.e. snake.py -v on -l models/ -se 10 -m ia
        args = parse_arguments()
        # print(vars(args))
        visual = args.visual                # enable visual mode
        sessions = args.sessions            # number of sessions
        model = args.load                   # filename of model to load or save
        modo = args.modo                    # set mode IA, Human, Trainning
        step_by_step = args.step_by_step    # set step by step mode
        width = args.width                  # width of board
        height = args.height                 # height of board

        iter_max = 0
        len_max = 0
        timer = 0.5 # 0.03
        direction = 0  # 0 up, 1 down, 2 left, 3 right
        action = 0
        EPISODES = sessions

        print(visual, sessions, model, modo, step_by_step)
        # t = False
        # if t:
        #    agent = QTABLEAgent(16, 4)
        #    agent.load(model)
        #    agent.save_csv(model)
        #    exit()
        # example. PLAY IA "snake -v off -l models/100sess.txt -se 10"
        if modo == 'ia':
            print("IA playing....")
            # Create SNAKE Game
            game = Stage(width, height)
            # create SNAKE interpreter object
            snakeInterpreter = SNAKEInterpreter(game)
            # craete Agent
            agent = QTABLEAgent(14, 4)
            # create pygame screen object
            if visual == 'on':
                screen = GameDraw('Learn2Slither', CELL_SIZE, width, height, 'ia')
            # Load model
            agent.load('./' + model)

            for e in range(EPISODES):
                print(e, "session")
                game.reset(direction)
                for iter in range(1000):
                    state = snakeInterpreter.get_state(direction)
                    action = agent.predict_action(state)
                    grid, game_over, game_over_msg, direction = game.move(action, direction)
                    if game_over:
                        if iter_max < iter:
                            iter_max = iter
                        if len_max < game.get_snake_len():
                            len_max = game.get_snake_len()
                        break
                    # --- Event handling --- get events in game to -> neccesary to clean buffer and avoid freeze
                    if visual == 'on':
                        for event in pg.event.get():
                            if event.type == pg.QUIT:
                                screen.quit()
                                exit()
                            elif event.type == pg.KEYDOWN:
                                print(event.key)
                                if event.key == pg.K_ESCAPE:
                                    print(event.key, pg.K_ESCAPE)
                                    break
                                if event.key == 1073741911 or event.key == 43:  # +
                                    timer = timer - 0.02
                                    break
                                if event.key == 1073741910 or event.key == 45:  # -
                                    timer = timer + 0.02
                                    break
                        type_actions = ['Down', 'Up', 'Right', 'Left']
                        info = {"Modo:": modo,
                                "Game:": e + 1,
                                "Moves:": iter + 1,
                                "Action:": type_actions[action],
                                "Length:": game.get_snake_len(),
                                "Max. Moves:": iter_max,
                                "Max. Length:": len_max}
                        screen.draw_game(grid, modo, info, state)  # window print
                    time.sleep(timer)
                    if iter_max < iter:
                        iter_max = iter
                    if len_max < game.get_snake_len():
                        len_max = game.get_snake_len()
                print("Session:", e, " Game Over:", game_over_msg, " length:", game.get_snake_len(), " duration:", iter, "state:", state)
            print("Game Over. Number of sessions:", EPISODES, "max length:", len_max, "max duration:", iter_max)
            if visual == 'on':
                screen.quit()
        # HUMAN PLAY
        elif modo == 'human':
            print("Human playing....")
            # exit()
            # Create SNAKE Game
            game = Stage(width, height)
            print("Game object create")
            # create SNAKE interpreter object
            snakeInterpreter = SNAKEInterpreter(game)
            print("Interpreter object create")
            # create pygame screen object
            visual = 'on'  # Human playing always visual on
            screen = GameDraw('Learn2Slither', CELL_SIZE, width, height, args.modo)
            game.reset()
            print("Game reset")
            game_over = False
            direction = 0  # UP
            timer = 0.5
            # Game Loop
            while not game_over:
                # --- Event handling --- get events in game to -> neccesary to clean buffer and avoid freeze
                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        break
                    elif event.type == pg.KEYDOWN:
                        if event.key == pg.K_ESCAPE:
                            break
                        elif event.key == pg.K_a:
                            if direction == 0:
                                direction = 2
                            elif direction == 1:
                                direction = 3
                            elif direction == 2:
                                direction = 1
                            elif direction == 3:
                                direction = 0
                        elif event.key == pg.K_d:
                            if direction == 0:
                                direction = 3
                            elif direction == 1:
                                direction = 2
                            elif direction == 2:
                                direction = 0
                            elif direction == 3:
                                direction = 1
                        if event.key == 1073741911 or event.key == 43:  # +
                            timer = timer - 0.02
                            break
                        if event.key == 1073741910 or event.key == 45:  # -
                            timer = timer + 0.02
                            break
                grid, game_over, game_over_msg = game.move(direction)
                state = snakeInterpreter.get_state()  # what is snake seeing
                print("State return", state)
                if visual == 'on':
                    info = {"modo:": modo,
                            "length:": game.get_snake_len()}
                    # print("kk", grid, modo, info, state)
                    screen.draw_game(grid, modo, info, state)  # window print
                    # print("kk1")
                    if game_over:
                        screen.draw_continue(grid, modo, info, state)
                        try_again = True
                        while try_again:
                            for event in pg.event.get():
                                if event.type == pg.QUIT:
                                    exit()
                                    break
                                elif event.type == pg.KEYDOWN:
                                    if event.key == pg.K_ESCAPE:
                                        exit()
                                        break
                                    elif event.key == pg.K_RETURN:
                                        game.reset()
                                        game_over = False
                                        direction = 0  # UP
                                        timer = 0.5
                                        try_again = False
                                        break
                                    else:
                                        exit()
                time.sleep(timer)
            print(direction, game_over_msg)
        # TRAIN
        elif modo == 'train':
            print("IA training....")
            # Create SNAKE Game
            game = Stage(width, height)
            # create SNAKE interpreter object
            snakeInterpreter = SNAKEInterpreter(game)
            # create Agent: 14 variables de estado (que veo en cada dirección) y 4 posibles movimientos
            agent = QTABLEAgent(STATE_SIZE, ACTION_SIZE)
            # create pygame screen object
            if visual == 'on':
                screen = GameDraw('Learn2Slither', CELL_SIZE, width, height, modo)

            for e in range(EPISODES):
                grid, game_over, game_over_msg, direction = game.reset(direction)
                iters_without_grow = 0
                state = snakeInterpreter.get_state(direction)
                for iter in range(1000):  # 500 timesteps per episode
                    action = agent.get_action(state)
                    # to avoid loop if not get lenght in x iters get 2 best action
                    if iters_without_grow > 30:
                        action = agent.get_second_best_action(state)
                        iters_without_grow = 0
                    # get reward from interpreter with choosen action and actual state
                    reward = snakeInterpreter.get_reward(action, state, direction)
                    old_snake_len = game.get_snake_len()
                    # update game, check if game over
                    grid, game_over, game_over_msg, direction = game.move(action, direction)

                    if (old_snake_len == game.get_snake_len()):
                        iters_without_grow += 1
                    else:
                        iters_without_grow = 0
                    # get new state
                    next_state = snakeInterpreter.get_state(direction)
                    # update QTable
                    agent.remember(state, action, reward, next_state, game_over)
                    state = next_state
                    # Check if game over
                    if game_over:
                        print("episode: {}/{}, timesteps: {}, msg: {}, length: {}, e: {:.2}".format(e+1, EPISODES, iter,  game_over_msg, game.get_snake_len(), agent.epsilon))
                        if iter_max < iter:
                            iter_max = iter
                        if len_max < game.get_snake_len():
                            len_max = game.get_snake_len()
                        break
                    if visual == 'on':
                        for event in pg.event.get():
                            if event.type == pg.QUIT:
                                screen.quit()
                                exit()
                            elif event.type == pg.KEYDOWN:
                                print(event.key)
                                if event.key == pg.K_ESCAPE:
                                    print(event.key, pg.K_ESCAPE)
                                    break
                                if event.key == 1073741911 or event.key == 43:  # +
                                    timer = timer - 0.02
                                    break
                                if event.key == 1073741910 or event.key == 45:  # -
                                    timer = timer + 0.02
                                    break
                        type_actions = ['Down', 'Up', 'Right', 'Left']
                        info = {"Modo:": modo,
                                "Game:": e + 1,
                                "Moves:": iter + 1,
                                "Action:": type_actions[action],
                                "Length:": game.get_snake_len(),
                                "Max. Moves:": iter_max,
                                "Max. Length:": len_max}
                        screen.draw_game(grid, modo, info, state)  # window print
                        time.sleep(timer)

                agent.end_episode()    
            print("Game Over. Number of sessions:", EPISODES, "max length:", len_max, "max duration:", iter_max)
            if visual == 'on':
                screen.quit()
            agent.save('./models/' + model + "_" + str( EPISODES) + ".qtable")
    except AssertionError as e:
        print(f"{e.__class__.__name__}: {e}")
        exit(1)
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")
        exit(1)
    finally:
        if args is not None and args.visual == "on":
            exit()


if __name__ == "__main__":
    main()
