import numpy as np;
class Agent:
    Agent_id =-1;
    position = np.inf;

    def __init__(self, p_agent_id:int, p_position:np.array):
        self.agent_id = p_agent_id;
        self.position = p_position;
    # def __init__(self,):
    #     self.agent_id = -1;
    #     self.position = np.inf;
    
    def Set_Agent_Id(self, p_agent_id:int):
        self.position = p_agent_id
    def Set_Position(self):
        return self.agent_id

    def Set_Position(self, p_position:np.array):
        self.position = p_position
    def get_Position(self, p_position:np.array):
        return self.position;
