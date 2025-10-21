class Environment:
    def __init__(self, width, height, initial_dirt_map, initial_agent_pos, mode):
        self.width = width
        self.height = height
        self.grid = initial_dirt_map
        self.agent_pos = initial_agent_pos
        self.score = 0
        self.steps = 0
        self.mode = mode

    def get_percept(self):
        x, y = self.agent_pos['x'], self.agent_pos['y']
        status_local = 'dirty' if (x, y) in self.grid else 'clean'
        
        bump = self._will_bump(self.agent_pos) 
        return (status_local, bump)

    def update_state(self, action, agent_pos):
        self.agent_pos = agent_pos

        if action == 'nothing':
            return

        if action == 'clean':
            x, y = self.agent_pos['x'], self.agent_pos['y']
            if (x, y) in self.grid:
                self.grid.remove((x, y))
                self.score += 5
        
        if action == 'forward':
            self.steps += 1
            if self.mode == 2:
                self.score -= 1

    # Bump into the walls of the environment
    def _will_bump(self, pos):
        x, y, dir = self.agent_pos['x'], self.agent_pos['y'], self.agent_pos['dir']
        return (x + dir[0] < 0) or (x + dir[0] >= self.width) or (y + dir[1] < 0) or (y + dir[1] >= self.height)

    # Print the current state of the board
    def print_board(self):
        x, y, dir = self.agent_pos['x'], self.agent_pos['y'], self.agent_pos['dir']
        for j in range(self.height - 1, -1, -1):
            for i in range(self.width):
                if (x, y) == (i, j):
                    if dir == (0, 1):
                        print("↑", end=" ")
                    elif dir == (0, -1):
                        print("↓", end=" ")
                    elif dir == (1, 0):
                        print("→", end=" ")
                    elif dir == (-1, 0):
                        print("←", end=" ")
                elif (i, j) in self.grid:
                    print("#", end=" ")
                else:
                    print("O", end=" ")
            print()
