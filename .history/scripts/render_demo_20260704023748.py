import time
from mpe2 import simple_spread_v3

env = simple_spread_v3.env(render_mode="human")

env.reset(seed=42)

print("Starting render demo...")

for agent in env.agent_iter():

    observation, reward, termination, truncation, info = env.last()

    if termination or truncation:
        action = None
    else:
        action = env.action_space(agent).sample()

    env.step(action)

    env.render()

    time.sleep(0.08)

env.close()

print("Finished.")