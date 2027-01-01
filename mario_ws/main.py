import gym
from nes_py.wrappers import JoypadSpace
import gym_super_mario_bros
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT


class CustomReward(gym.Wrapper):
    time_mult = 1
    pos_mult = 1
    
    def step(self, action):
        state, reward, terminated, truncated, info = self.env.step(action)

        if info.get("flag_get"):
            reward += 50

        reward += info.get("time") * self.time_mult
        reward += info.get("x_pos") * self.pos_mult
        
        return state, reward, terminated, truncated, info
    
env = gym_super_mario_bros.make('SuperMarioBros-v3', apply_api_compatibility=True, render_mode='human')
env = JoypadSpace(env, SIMPLE_MOVEMENT)
env = CustomReward(env)
    
done = True
for step in range(5000):
    if done:
        state, info = env.reset()
    state, reward, terminated, truncated, info = env.step(env.action_space.sample())
    done = terminated or truncated
    env.render()
    print(reward, info.get("x_pos"))

env.close()