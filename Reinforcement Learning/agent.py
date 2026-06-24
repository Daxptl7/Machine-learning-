import flappy_bird_gymnasium
import gymnasium as gym
from dqn import DQN


#device Setups
if torch.backends.mps.is_available():
    device = "mps"
elif torch.cuda.is_available():
    device = "cuda"
else:
    device="cpu"

#run

def run(self,s_training = True , render = False):
    env = gymnasium.make("FlappyBird-v0", render_mode="human" if render else False)

    num_state=env.observation_space.shape[0] 
    num_actions = env.action_space.n
    
    policy_dqn = DQN(num_state , num_actions ).to(device)

    state , _ = env.reset()
    while True:
        # Next action:
        # (feed the observation to your agent here)
        action = env.action_space.sample()

        # Processing:terminated -> Done
        next_state, reward, terminated, _, _ = env.step(action)
        
        # Checking if the player is still alive
        if terminated:
            break

    env.close()



