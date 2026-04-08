import logging
import gymnasium as gym
from gymnasium.wrappers import RecordEpisodeStatistics, RecordVideo
import matplotlib
matplotlib.use('Agg')  # 👈 add this BEFORE importing pyplot
 
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
 
# Training configuration
training_period = 250          # Record video every 250 episodes
num_training_episodes = 1000   # Total training episodes
env_name = "CartPole-v1"
 
# Set up logging
logging.basicConfig(level=logging.INFO, format="%(message)s")
 
# Create environment
env = gym.make(env_name, render_mode="rgb_array")
 
# Record videos periodically
env = RecordVideo(
    env,
    video_folder="cartpole-training",
    name_prefix="training",
    episode_trigger=lambda x: x % training_period == 0
)
 
# Track episode statistics
env = RecordEpisodeStatistics(env)
 
print(f"Starting training for {num_training_episodes} episodes")
print(f"Videos will be recorded every {training_period} episodes")
print("Videos saved to: cartpole-training/")
 
# Training loop
for episode_num in range(num_training_episodes):
    obs, info = env.reset()
    episode_over = False
 
    while not episode_over:
        # Random policy (replace with your RL agent)
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        episode_over = terminated or truncated
 
    # Log episode statistics
    if "episode" in info:
        episode_data = info["episode"]
        logging.info(
            f"Episode {episode_num}: "
            f"reward={episode_data['r']:.1f}, "
            f"length={episode_data['l']}, "
            f"time={episode_data['t']:.2f}s"
        )
 
    # Additional analysis every 1000 episodes
    if episode_num % 1000 == 0:
        recent_rewards = list(env.return_queue)[-100:]
        if recent_rewards:
            avg_recent = sum(recent_rewards) / len(recent_rewards)
            print(
                f" -> Average reward over last 100 episodes: {avg_recent:.1f}"
            )
 
env.close()
 
# Plot learning progress
episodes = range(len(env.return_queue))
rewards = list(env.return_queue)
 
plt.figure(figsize=(10, 6))
plt.plot(episodes, rewards, alpha=0.3, label="Episode Rewards")
 
# Moving average
window = 100
if len(rewards) > window:
    moving_avg = [
        sum(rewards[i:i + window]) / window
        for i in range(len(rewards) - window + 1)
    ]
    plt.plot(
        range(window - 1, len(rewards)),
        moving_avg,
        label=f"{window}-Episode Moving Average",
        linewidth=2
    )
 
plt.xlabel("Episode")
plt.ylabel("Reward")
plt.title("Learning Progress")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig("plot.png")