import gymnasium as gym
import numpy as np
import random
from collections import deque
import torch
import torch.nn as nn
import torch.optim as optim
import time
# ============================
# DQN Neural Network
# ============================
class DQN(nn.Module):
   def __init__(self, state_size, action_size):
       super().__init__()
       self.fc1 = nn.Linear(state_size, 24)
       self.fc2 = nn.Linear(24, 24)
       self.fc3 = nn.Linear(24, action_size)
   def forward(self, x):
       x = torch.relu(self.fc1(x))
       x = torch.relu(self.fc2(x))
       return self.fc3(x)
# ============================
# Hyperparameters
# ============================
EPISODES = 50
GAMMA = 0.99
EPSILON = 1.0
EPSILON_MIN = 0.05
EPSILON_DECAY = 0.995
LR = 0.001
BATCH_SIZE = 64
MEMORY_SIZE = 10000
# ============================
# ENVIRONMENT (WITH RENDER)
# ============================
env = gym.make("CartPole-v1", render_mode="human")
state_size = env.observation_space.shape[0]
action_size = env.action_space.n
# ============================
# MODEL SETUP
# ============================
model = DQN(state_size, action_size)
optimizer = optim.Adam(model.parameters(), lr=LR)
loss_fn = nn.MSELoss()
memory = deque(maxlen=MEMORY_SIZE)
# ============================
# ACTION SELECTION
# ============================
def choose_action(state, epsilon):
   if random.random() < epsilon:
       return random.randrange(action_size)
   state = torch.FloatTensor(state)
   with torch.no_grad():
       return torch.argmax(model(state)).item()
# ============================
# EXPERIENCE REPLAY
# ============================
def replay():
   if len(memory) < BATCH_SIZE:
       return
   batch = random.sample(memory, BATCH_SIZE)
   states, actions, rewards, next_states, dones = zip(*batch)
   states = torch.FloatTensor(states)
   actions = torch.LongTensor(actions)
   rewards = torch.FloatTensor(rewards)
   next_states = torch.FloatTensor(next_states)
   dones = torch.FloatTensor(dones)
   q_values = model(states)
   q_selected = q_values.gather(1, actions.unsqueeze(1)).squeeze()
   with torch.no_grad():
       next_q = model(next_states).max(1)[0]
   targets = rewards + GAMMA * next_q * (1 - dones)
   loss = loss_fn(q_selected, targets)
   optimizer.zero_grad()
   loss.backward()
   optimizer.step()
# ============================
# TRAINING + SIMULATION
# ============================
epsilon = EPSILON
for episode in range(EPISODES):
   state, _ = env.reset()
   total_reward = 0
   while True:
       action = choose_action(state, epsilon)
       next_state, reward, terminated, truncated, _ = env.step(action)
       done = terminated or truncated
       memory.append((state, action, reward, next_state, done))
       state = next_state
       total_reward += reward
       replay()
       # This line makes window stay open
       time.sleep(0.02)
       if done:
           break
   epsilon = max(EPSILON_MIN, epsilon * EPSILON_DECAY)
   print(f"Episode {episode+1}, Score: {total_reward}, Epsilon: {epsilon:.3f}")
env.close()
# ============================
# Notes
# ============================
# Learning Rate (α - Alpha)
# Discount Factor (γ - Gamma)
# Exploration Rate (ε - Epsilon)
# Alpha Effect:
# 0.1 -> slow learning
# 0.5 -> moderate learning
# 1.0 -> only new information used