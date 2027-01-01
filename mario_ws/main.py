import gym
from nes_py.wrappers import JoypadSpace
import gym_super_mario_bros
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT
import cv2
import numpy as np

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

env = gym_super_mario_bros.make('SuperMarioBros-v3', apply_api_compatibility=True, render_mode='rgb_array')
env = JoypadSpace(env, SIMPLE_MOVEMENT)
env = CustomReward(env)

done = True

frame_buffer = np.array([])
reward_buffer = np.array([])
state_buffer = np.array([])

for step in range(128):
    # Frame stacking
    frame_x4 = np.array([])
    action = env.action_space.sample()
    for i in range(4):
        if done:
            state, info = env.reset()

        state, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated

        frame = env.render()
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("image.jpeg", frame)
        frame_x4.append(frame)

    frame_buffer.append(frame_x4)
    reward_buffer.append(reward)
    state_buffer.append(state)
    print(frame_x4.shape)

env.close()