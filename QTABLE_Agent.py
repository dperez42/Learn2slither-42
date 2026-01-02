import numpy as np
import random
import json

class QTABLEAgent:
    def __init__(self, state_size, action_size):
        """Q-learning.
            Q(s,a)=Q(s,a)+α[r + γmaxa' Q(s′-,a′)−Q(s,a)]
            s: current state
            a: action taken
            r: reward recieved after taking action a
            s`: next stage after performing action a
            α : (learning rate) controlling how much new information overrides old
            γ : (gamma)discount factor for future rewards
            This equation updates the Q-value based on the current reward 
            and the best future Q-value possible from the next state.
        """
        self.state_size = state_size
        self.action_size = action_size
        
        self.Q = {}             # the Q-Table initialized to zero; it stores expected rewards for each state-action pair.
        # Store as key:value where key = state and value rewards of posible actions

        self.gamma = 0.95       # Discount factor giving more weight to immediate rewards.
        self.epsilon = 1.0      # Probability of exploration vs exploitation; starts higher to explore more.
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995

        self.learning_rate = 0.001 #Learning rate that controls how much new information overrides old information.
        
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
## Aqui tiene en cuenta el hgame over
        next_max = np.max(self.Q[next_state_str]) if game_over == False else 0

        #  Q(s,a)=Q(s,a)+α[r + γmaxa' Q(s′-,a′)−Q(s,a)]
        self.Q[state_str][action_index] = old_Q_value + self.learning_rate * (reward + self.gamma * next_max - old_Q_value)

        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

    def get_action(self, state):
        state_str = str(state)
        if np.random.rand() <= self.epsilon:
            return random.randrange(self.action_size)
        elif state_str not in self.Q:
            self.Q[state_str] = np.zeros(self.action_size)
        return np.argmax(self.Q[state_str])
    
    def predict_action(self, state):
        state_str = str(state)
        # State not in Qtable create init zero
        if state_str not in self.Q:
            self.Q[state_str] = np.zeros(self.action_size)
        # return the index of greater reward action
        return np.argmax(self.Q[state_str])

    def get_Q_Table(self):
        return self.Q

    def save(self, filename):
        model_data = {
            'qtable': {str(k): v.tolist() for k, v in self.Q.items()},
            'epsilon': self.epsilon
        }
        with open(filename, 'w') as f:
            json.dump(model_data, f)

    def load(self, filename):
        self.Q = {} 
        with open(filename, 'r') as f:
            model_data = json.load(f)
        #self.Q = {eval(k): np.array(v) for k, v in model_data['qtable'].items()}
        self.epsilon = model_data['epsilon']
        for obj in model_data["qtable"]:
            key = obj
            value = model_data["qtable"][obj]
            self.Q[key]=value
        print( "model ", filename, " succesfully load.")
