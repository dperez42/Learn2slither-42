from QTABLE_Agent import QTABLEAgent
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT,STATE_SIZE,HIDDEN_SIZE,ACTION_SIZE,BATCH_SIZE
from random import randint
from SNAKE_game_v1 import Stage
from SNAKE_Interpreter_v1 import SNAKEInterpreter
# import pygame as pg
# from GameDraw import GameDraw
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from GameDraw import GameDraw
import time
import pygame as pg


def main():
    # Create SNAKE Game
    game = Stage(GRID_WIDTH, GRID_HEIGHT)
    # create SNAKE interpreter object
    snakeInterpreter = SNAKEInterpreter(game)
    # craete Agent
    agent = QTABLEAgent(16, 4)
    # create pygame screen object
    screen = GameDraw('Learn2Slither', GRID_WIDTH*CELL_SIZE+10+80+CELL_SIZE, GRID_HEIGHT*CELL_SIZE+10+300 + CELL_SIZE+20)       

    game.print()
    print(game.state)
    game.move(1) #up
    game.print()
    print(game.state)
    print(game.get_snake_len())

    print(snakeInterpreter.get_reward(1))
    
    play = True
    if play:
        print("play")
        model = 100000
        agent.load('./models/model_'+str(model)+".qtable")
        state = '[2, 10, 10, 10, 9, 1, 10, 10, 8, 10, 10, 10, 3, 10, 10, 10]' #[-15.94796381222458, -7.075075302316915, -7.066736439656516, -7.071691497664352]
        predict = agent.predict_action(state)
        print(predict)
        game.reset()
        game.print()
        for iter in range(200):
            print("time:", time)
            state = game._get_state()[0]
            action = agent.get_action(state)
            char_actions = ['down', 'up', 'right', 'left']
            print("iters:", iter, " state:", state, " move:", char_actions[action])
            next_state, grid, game_over, game_over_msg = game.move(action)
            if game_over:
               game.print()
               print("game Over:", game_over_msg)
               exit()
            # --- Event handling --- get events in game to -> neccesary to clean buffer and avoid freeze
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    break
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        break
            screen.draw_game(game.grid, action, False, 'game_over_msg', [10, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 10, 10, 4, 0, 0, 0, 0, 0, 0, 2, 2, 1, 10]) # window print
            time.sleep(0.5)
        screen.quit()
    else:
        EPISODES = 100000
        for e in range(EPISODES):
            state, grid, game_over, game_over_msg = game.reset()
            for iter in range(300):  # 500 timesteps per episode
                action = agent.get_action(state)
                # get reward from interpreter
                reward, game_over, game_over_msg = snakeInterpreter.get_reward(action)
                if game_over == False:
                    game.move(action)
############### que hacer con el next state
                next_state = game.state
                agent.remember(state, action, reward, next_state, game_over)
                state = next_state
                if game_over:
                    print("episode: {}/{}, timesteps: {}, msg: {}, reward: {}, e: {:.2}".format(e+1, EPISODES, iter,  game_over_msg, reward, agent.epsilon))
                    break
        #print(agent.get_Q_Table())
        agent.save('./models/model_'+str(EPISODES)+".qtable")

if __name__ == "__main__":
    main()