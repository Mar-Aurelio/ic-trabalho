from AgentReactive import *
from AgentModel import *
from Enviroment import *
from Modules import *
import time
import random

MODEL_POINTS = 0
REACTIVE_POINTS = 0
ITERATIONS = 20
MODE = 2

for _ in range(ITERATIONS):
    dirt_model = set()
    dirt_reactive = set()

    # Set random starting conditions
    width = random.randint(4, 16)
    height = random.randint(4, 16)
    random_pos = (random.randint(0, width - 1), random.randint(0, height - 1))
    for j in range(height):
        for i in range(width):
            if random.random() < 0.4:
                dirt_model.add((i, j))
                dirt_reactive.add((i, j))

    # Start both agents and environments
    agent_model = AgentModel(random_pos)
    ambient_model = Environment(width=width, height=height, initial_dirt_map=dirt_model, initial_agent_pos=agent_model.agent_pos, mode=MODE)
    agent_reactive = AgentReactive(random_pos)
    ambient_reactive = Environment(width=width, height=height, initial_dirt_map=dirt_reactive, initial_agent_pos=agent_reactive.agent_pos, mode=MODE)

    # Print start position
    ambient_model.print_board()
    print()
    ambient_reactive.print_board()
    print("\n")

    for _ in range(800):
        print("Model agent:")

        perception_model = ambient_model.get_percept()
        action_model = agent_model.decide_action(perception_model)
        agent_model.update_internal_state(perception_model, action_model)
        ambient_model.update_state(action_model, agent_model.agent_pos)
        print("Action:", action_model)

        ambient_model.print_board()
        print("---------")
        print("---------")

        print("Reactive agent:")
        
        perception_reactive = ambient_reactive.get_percept()
        action_reactive = agent_reactive.decide_action(perception_reactive)
        ambient_reactive.update_state(action_reactive, agent_reactive.agent_pos)
        print("Action:", action_reactive)

        ambient_reactive.print_board()
        print("=========")
    MODEL_POINTS += ambient_model.score
    REACTIVE_POINTS += ambient_reactive.score

print(f"Final averages:\nModel: {MODEL_POINTS/ITERATIONS}\nReactive: {REACTIVE_POINTS/ITERATIONS}")
