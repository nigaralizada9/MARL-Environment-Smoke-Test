from mpe2 import simple_spread_v3

env = simple_spread_v3.env(render_mode="human")

env.reset(seed=42)

print("Environment created successfully!")
print("Agents:", env.agents)

env.close()

from mpe2 import simple_spread_v3

# Environment oluştur
env = simple_spread_v3.env(render_mode="human")

# Ortamı başlat
env.reset(seed=42)

print("=== MARL Smoke Test Started ===")
print("Agents:", env.agents)

step = 0

for agent in env.agent_iter():

    observation, reward, termination, truncation, info = env.last()

    print(f"\nStep {step}")
    print(f"Current Agent : {agent}")
    print(f"Reward        : {reward}")

    if termination or truncation:
        action = None
        print("Episode finished for this agent.")
    else:
        action = env.action_space(agent).sample()
        print(f"Random Action : {action}")

    env.step(action)
    step += 1

    # Çok uzun sürmesin
    if step >= 30:
        break

env.close()

print("\n=== Smoke Test Finished Successfully ===")


import time
env.step(action)

env.render()

time.sleep(0.05)
