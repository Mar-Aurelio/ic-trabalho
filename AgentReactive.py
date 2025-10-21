import random

class AgentReactive:
    def __init__(self, initial_pos):
        self.agent_pos = { 'x': initial_pos[0], 'y': initial_pos[1], 'dir': (0, 1) }

    def decide_action(self, percept):
        status, bump = percept
        if status == 'dirty':
            return 'clean'

        # If path is blocked turn
        # Also turn randomly to avoid being stuck to the walls
        if bump or random.random() < 0.2:
            all_dir = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            all_dir.remove(self.agent_pos['dir'])
            self.agent_pos['dir'] = all_dir[random.randint(0, 2)]
            return 'turn'
        # Else move forward
        else:
            self.agent_pos['x'] += self.agent_pos['dir'][0]
            self.agent_pos['y'] += self.agent_pos['dir'][1]
            return 'forward'
