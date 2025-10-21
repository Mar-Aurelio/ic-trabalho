from Modules import *

class AgentModel:
    def __init__(self, initial_pos):
        self.visited = {}
        self.map = Graph()
        self.want_path = Stack()
        self.agent_pos = { 'x': initial_pos[0], 'y': initial_pos[1], 'dir': (0, 1) }
        self.want_path.push((initial_pos[0], initial_pos[1] + 1))
        self.map.addVertice((initial_pos[0], initial_pos[1]))
        self.add_close_positions()

    def update_internal_state(self, percept, last_action):
        status, bump = percept
        x, y, dir = self.agent_pos['x'], self.agent_pos['y'], self.agent_pos['dir']
        self.visited[(x, y)] = 'clean' if status == 'clean' else 'dirty'
        
        if last_action == 'clean':
            self.visited[(x, y)] = 'clean'
        elif last_action == 'nothing':
            print("Agente is done, nothing to do")
            return
        elif bump:
            self.map.removeEdge(((x, y), (x + dir[0], y + dir[1])))
            self.want_path = self.find_optimal_path()
        elif last_action == 'forward':
            self.agent_pos['x'] += self.agent_pos['dir'][0]
            self.agent_pos['y'] += self.agent_pos['dir'][1]
            x, y = self.agent_pos['x'], self.agent_pos['y']
            if (x, y) not in self.visited:
                self.add_close_positions()

        if last_action == 'turn_right':
            if dir == (0, 1): self.agent_pos['dir'] = (1, 0)
            elif dir == (1, 0): self.agent_pos['dir'] = (0, -1)
            elif dir == (0, -1): self.agent_pos['dir'] = (-1, 0)
            elif dir == (-1, 0): self.agent_pos['dir'] = (0, 1)
        elif last_action == 'turn_left':
            if dir == (1, 0): self.agent_pos['dir'] = (0, 1)
            elif dir == (0, -1): self.agent_pos['dir'] = (1, 0)
            elif dir == (-1, 0): self.agent_pos['dir'] = (0, -1)
            elif dir == (0, 1): self.agent_pos['dir'] = (-1, 0)

        x, y = self.agent_pos['x'], self.agent_pos['y']
        if not (x, y) in self.visited:
            self.visited[(x, y)] = 'unknown'

        if not self.want_path == None and self.want_path.isEmpty():
            self.want_path = self.find_optimal_path()

    def decide_action(self, percept):
        status, bump = percept
        if status == 'dirty':
            return 'clean'

        x, y, dir = self.agent_pos['x'], self.agent_pos['y'], self.agent_pos['dir']

        # If there is no path, agent is done with it's task
        if self.want_path == None:
            return 'nothing'

        # Use where the agent wants to go to decide movement direction
        xw, yw = self.want_path.peek()
        dir_vec = (xw - x, yw - y)

        # Move if the current direction and wanted direction are aligned and the agent is not blocked
        if dir == dir_vec and not bump:
            self.want_path.pop()
            return 'forward'

        # Else turn
        else:
            if dir == (0, 1):
                if dir_vec[0] < 0:
                    return 'turn_left'
                else:
                    return 'turn_right'
            elif dir == (0, -1):
                if dir_vec[0] < 0:
                    return 'turn_right'
                else:
                    return 'turn_left'
            elif dir == (1, 0):
                if dir_vec[1] < 0:
                    return 'turn_right'
                else:
                    return 'turn_left'
            else:
                if dir_vec[1] < 0:
                    return 'turn_left'
                else:
                    return 'turn_right'

        raise Exception("could not process action")

    # Add and connect the positions around the agent
    def add_close_positions(self):
        x, y = self.agent_pos['x'], self.agent_pos['y']
        self.map.addVertice((x + 1, y))
        self.map.addEdge(((x, y), (x + 1, y)))
        self.map.addVertice((x - 1, y))
        self.map.addEdge(((x, y), (x - 1, y)))
        self.map.addVertice((x, y + 1))
        self.map.addEdge(((x, y), (x, y + 1)))
        self.map.addVertice((x, y - 1))
        self.map.addEdge(((x, y), (x, y - 1)))

    # Find the fastest path from the current postion to the nearest not visited postions
    def find_optimal_path(self):
        x, y = self.agent_pos['x'], self.agent_pos['y']
        # BFS
        origin = (x, y)
        adj_list = self.map.adj_list()
        queue = Queue()
        seen = set()
        parent = {}
        queue.enqueue(origin)
        seen.add(origin)
        parent[origin] = None
        while not queue.isEmpty():
            curr = queue.dequeue()
            if not curr in self.visited:
                # Build path
                path = Stack()
                traceback = curr
                while not parent[traceback] == None:
                    path.push(traceback)
                    traceback = parent[traceback]
                return path
            curr_adj = adj_list[curr]
            for v in curr_adj:
                if v not in seen:
                    parent[v] = curr
                    queue.enqueue(v)
                    seen.add(v)
        # If no position is found, None is returned meaning the agent is done
        return None
