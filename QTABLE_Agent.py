import numpy as np
import random
import json
import csv

class QTABLEAgent:
    def __init__(self, state_size, action_size):
        """Q-learning.
            Q(s,a)=Q(s,a)+α[r + γmaxa' Q(s′-,a′)−Q(s,a)]
            s: current state
            a: action taken
            r: reward recieved after taking action a
            s`: next stage after performing action a
            α : (learning rate) controlling how much new information overrides old
            γ : (gamma) discount factor for future rewards
            This equation updates the Q-value based on the current reward 
            and the best future Q-value possible from the next state.
        """
        self.state_size = state_size
        self.action_size = action_size
        
        self.Q = {}             # the Q-Table initialized to zero; it stores expected rewards for each state-action pair.
        # Store as key:value where key = state and value rewards[] of posible actions

        self.gamma = 0.95       # Discount factor giving more weight to immediate rewards.
        
        # reset epsilon in each trainning episode?????
        self.epsilon = 1.0  # Probability of exploration vs explotation; starts higher to explore more. begin 1.0 -> 100%
        self.epsilon_min = 0.01  # Leave a little probability of do any diferent when trainning  default: 0.01 
        self.epsilon_decay = 0.997 # 0.9995 How decay the probability of tray other moes than give by state in Q Table
        
        #Learning Rates: 0.1 - 0.2 Controls how much new information overrides old information
        # too high forget old apprendice.
        self.learning_rate = 0.10 # 0.1 y 0.2 Learning rate that controls how much new information overrides old information.
        
    def remember(self, state, action_index, reward, next_state, game_over):
        """ Store state-action-reward-next_state-game-over in memory"""
        # transform arrays to string
        state_str = str(state)
        next_state_str = str(next_state)
        
        # Check if state and next_state are in Qtable, if not -> created with posibles rewards to zero
        if state_str not in self.Q:
            self.Q[state_str] = np.zeros(self.action_size)
        if next_state_str not in self.Q:
            self.Q[next_state_str] = np.zeros(self.action_size)

        # get actual Q value
        old_Q_value = self.Q[state_str][action_index]
        
        ## Aqui tiene en cuenta el game over
        ## Take maximun value of next state to reinforce the action taken (learnin_rate = 0.01 and gamma = 0.95)
        next_max = np.max(self.Q[next_state_str]) if game_over == False else 0

        #  Q(s,a)=Q(s,a)+α[r + γmaxa' Q(s′-,a′)−Q(s,a)]
        # next_max = np.max(self.qtable[new_vision_key])
        # self.Q[state_str][action_index] = (1 - self.learning_rate) * old_Q_value + self.learning_rate * (reward + self.gamma * next_max)
        self.Q[state_str][action_index] = old_Q_value + self.learning_rate * (reward + self.gamma * next_max - old_Q_value)

        #if self.epsilon > self.epsilon_min:
        #    self.epsilon *= self.epsilon_decay

    def get_action(self, state):
        state_str = str(state)
        # exploration vs exploitation (posibility of done random moves even get value from Qtable)
        if np.random.rand() <= self.epsilon:
            #print("random action:")
            return random.randrange(self.action_size-1)
        elif state_str not in self.Q:
            # create the new state
            self.Q[state_str] = np.zeros(self.action_size)
            # return a random number in the range of the action_size
            #print("random action:")
            return random.randrange(self.action_size-1)
        #print("qtable action:")
        return np.argmax(self.Q[state_str])

    def get_second_best_action(self,state):
        state_str = str(state)
        print(state_str)
        if state_str not in self.Q:
            print("null")
            # create the new state
            self.Q[state_str] = np.zeros(self.action_size)
        print(self.Q[state_str])
        #sorted_arr = sorted(self.Q[state_str])
        max_perc = max(self.Q[state_str][0],self.Q[state_str][1],self.Q[state_str][2])
        min_perc = min(self.Q[state_str][0],self.Q[state_str][1],self.Q[state_str][2])
        print (max_perc, min_perc)
        if self.Q[state_str][0]< max_perc and self.Q[state_str][0]> min_perc:
            #print("0")
            return 0
        if self.Q[state_str][1]< max_perc and self.Q[state_str][1]> min_perc:
            #print("1")
            return 1
        if self.Q[state_str][2]< max_perc and self.Q[state_str][2]> min_perc:
            #print("2")
            return 2
        return random.randrange(self.action_size-1)
    
    def predict_action(self, state):
        state_str = str(state)
        # State not in Qtable create init zero
        if state_str not in self.Q:
            print("no in Q:", state_str)
            act = random.randrange(self.action_size-1)
            print(act)
            # return a random number in the range of the action_size
            return act
        # return the index of greater reward action
        return np.argmax(self.Q[state_str])

    def get_Q_Table(self):
        return self.Q

    def end_episode(self):
        self.epsilon = max(
            self.epsilon_min,
            self.epsilon * self.epsilon_decay
        )
        return 
    
    def save(self, filename):
        model_data = {
            'gamma':self.gamma,
            'learning_rate':self.learning_rate,
            'epsilon_decay': self.epsilon_decay,
            'epsilon_min': self.epsilon_min,
            'qtable': {str(k): v.tolist() for k, v in self.Q.items()},
        }
        with open(filename, 'w') as f:
            json.dump(model_data, f)

    def save_csv(self, filename):
        table = self.get_Q_Table()
        try:
            with open(filename[:-3]+'csv', mode="w", newline="", encoding="utf-8") as file:
                for key in table:
                    key_str = str(key)
                    key_str = key_str[1:]
                    key_str = key_str[:-1]
                    #print(key_str)
                    file.write(key_str)
                    file.write('\n')
            print("CSV file '",filename, "' saved successfully.")
        except Exception as e:
            print(f"Error saving CSV: {e}")
    
    # function to load Qtable model
    def load(self, filename):
        print( "Trying to load model ", filename, " load succesfully.")
        self.Q = {} 
        try:
            with open(filename, 'r') as f:
                model_data = json.load(f)
            self.gamma = model_data['gamma']
            self.learning_rate = model_data['learning_rate']
            self.epsilon_decay = model_data['epsilon_decay']
            self.epsilon_min = model_data['epsilon_min'],
            for obj in model_data["qtable"]:
                key = obj
                value = model_data["qtable"][obj]
                self.Q[key]=value
            # check id data is correct
            #if      :
            #    print( "Error:  ", filename, " load succesfully.")
            print( "model ", filename, " load succesfully.")
        except FileNotFoundError:
            print("Error: The model file was not found.")
            exit()
        except PermissionError:
            print("Error: You do not have permission to access this file.")
            exit()
        except Exception as e:
            print(f"Unexpected error: {e}")
            exit()
        
