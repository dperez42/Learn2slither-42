from QTABLE_Agent import QTABLEAgent
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT,STATE_SIZE,HIDDEN_SIZE,ACTION_SIZE,BATCH_SIZE
from random import randint
from SNAKE_game import Stage
from SNAKE_Interpreter import SNAKEInterpreter
import pygame as pg
from GameDraw import GameDraw
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def plot_rewards(rewards):
    plt.figure(figsize=(10, 5))
    plt.plot(rewards)
    plt.title('Total Rewards per Episode')
    plt.xlabel('Episode')
    plt.ylabel('Total Reward')
    plt.grid(True)
    plt.show()



def main():
    # Create SNAKE Game
    game = Stage(GRID_WIDTH, GRID_HEIGHT)
    # create SNAKE interpreter object
    snakeInterpreter = SNAKEInterpreter(game)
    # craete Agent
    agent = QTABLEAgent(STATE_SIZE, ACTION_SIZE)

    # create pygame screen object
    screen = GameDraw('Learn2Slither', GRID_WIDTH*CELL_SIZE+10+80+CELL_SIZE, GRID_HEIGHT*CELL_SIZE+10+300 + CELL_SIZE+20)       
    
    play = True
    
    if play:
        #[10, 0, 1, 2, 2, 0, 0, 0, 0, 0, 0, 10, 10, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 10]":[-6.417505023695059, -3.5857802805548262, -3.589436795878684, -3.5877523178838806]
        # down = 0,up = 1,right = 2, left = 3
        model = 500000
        agent.load('./models/model_'+str(model)+".qtable")
        #print(agent.get_Q_Table())
        print("play")
        state = '[10, 0, 1, 2, 2, 0, 0, 0, 0, 0, 0, 10, 10, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 10]' # [-6.417505023695059, -3.5857802805548262, -3.589436795878684, -3.5877523178838806]
        predict = agent.predict_action('[10, 0, 1, 2, 2, 0, 0, 0, 0, 0, 0, 10, 10, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 10]')
        print(predict)
        state ='[10, 0, 0, 2, 2, 2, 1, 0, 0, 0, 0, 10, 10, 0, 0, 0, 0, 4, 4, 1, 0, 0, 0, 10]' #: [-0.005024197695152764, 0.0, 0.0, 0.0]
        predict = agent.predict_action(state)
        print(predict)
        state = '[10, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 10, 10, 4, 0, 0, 0, 0, 0, 0, 2, 2, 1, 10]' #: [-0.04891731506375891, -0.051211319255985294, -1.6091950000000002, -2.412585805]
        predict = agent.predict_action(state)
        print(predict)
        game.reset()
        game.print()
        for time in range(100):
            print("time:", time)
            state = game._get_state()[0]
            action = agent.get_action(state)
            char_actions = ['down', 'up', 'right', 'left']
            print("time:", time, " state:", state, " move:", char_actions[action])
            next_state, grid, game_over, game_over_msg = game.move(action)
            if game_over:
               game.print()
               print("game Over:", game_over_msg)
               exit()
            screen.draw_game(game.grid, action, False, 'game_over_msg', [10, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 10, 10, 4, 0, 0, 0, 0, 0, 0, 2, 2, 1, 10]) # window print
           # pg.time.delay(200)
        
    else:
        print("start training")
        game_over = False
        rewards_all_episodes = []
        total_rewards = 0
        EPISODES = 500000
        for e in range(EPISODES):
            state, grid, game_over, game_over_msg = game.reset()
            #game.print()
            #print(state)
            total_rewards = 0
            for time in range(300):  # 500 timesteps per episode
                action = agent.get_action(state)
                #print("action:",action)
                # get reward from interpreter
                reward, game_over, game_over_msg = snakeInterpreter.get_reward(action)
                #print("reward",reward)
                if game_over == False:
                    game.move(action)
                next_state = snakeInterpreter.get_state()
                #game.print()
                #print(next_state)
                agent.remember(state, action, reward, next_state, game_over)
                #print(agent.get_Q_Table())
                state = next_state
                total_rewards += reward
                if game_over:
                    print("episode: {}/{}, timesteps: {}, msg: {}, reward: {}, e: {:.2}".format(e+1, EPISODES, time,  game_over_msg, reward, agent.epsilon))
                    #screen.draw_game(grid, action, game_over, game_over_msg, state[0])
                    break
            rewards_all_episodes.append(total_rewards)
        plot_rewards(rewards_all_episodes)
        agent.save('./models/model_'+str(EPISODES)+".qtable")


if __name__ == "__main__":
    main()