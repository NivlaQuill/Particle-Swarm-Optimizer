import numpy as np;
class Agent:
    Agent_id =-1;
    position = np.inf;
    agent_score = np.inf;

    def __init__(self, p_agent_id:int, p_position:np.array, p_agent_score:float):
        self.agent_id = p_agent_id;
        self.position = p_position;
        self.agent_score = p_agent_score;
    # def __init__(self,):
    #     self.agent_id = -1;
    #     self.position = np.inf;
    
    def Set_Agent_Id(self, p_agent_id:int):
        self.position = p_agent_id
    def Get_Agent_Id(self):
        return self.agent_id
    
    def Set_Position(self, p_position:np.array):
        self.position = p_position
    def Get_Position(self):
        return self.position

    def Set_Agent_Score(self, p_Agent_Score: float):
        self.agent_score = p_Agent_Score;
    def Get_Agent_Score(self):
        return self.agent_score;

        
