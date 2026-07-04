from mpe2 import simple_spread_v3

env = simple_spread_v3.env(render_mode="human")

env.reset(seed=42)

print("Environment created successfully!")
print("Agents:", env.agents)

env.close()