from particle import ClassAgent;
import numpy as np
class Particle:
    _particle_agent:ClassAgent.Agent = ClassAgent.Agent(p_agent_id=-1, p_agent_score=np.inf, p_position=np.inf);
    _particle_best_agent:ClassAgent.Agent = ClassAgent.Agent(p_agent_id=-1, p_agent_score=np.inf,p_position= np.inf)
    _particle_velocity:ClassAgent.Agent = np.zeros;

    def __init__(self, p_agent:ClassAgent.Agent, p_best_agent:ClassAgent.Agent, p_velocity: np.ndarray):
        self._particle_agent = p_agent;
        self._particle_best_agent = p_best_agent;
        self._particle_velocity = p_velocity;

    def Get_Particle_Agent(self):
        return self._particle_agent;
    def Set_Particle_Agent(self, p_agent):
        self._particle_agent = p_agent;

    def Set_Particle_Best_Agent(self, p_best_agent):
        self._particle_best_agent = p_best_agent;
    def Get_Particle_Best_Agent(self):
        return self._particle_best_agent;
    
    def Set_Particle_Velocity(self, p_velocity):
        self._particle_velocity = p_velocity;
    def Get_Particle_Velocity(self):
        return self._particle_velocity;
        
 