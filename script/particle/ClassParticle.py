from particle import ClassAgent;
class Particle:
    particle_agent:ClassAgent.Agent = ClassAgent.Agent();
    particle_best_agent:ClassAgent.Agent = ClassAgent.Agent();

    def __init__(self, p_agent:ClassAgent.Agent, p_best_agent:ClassAgent.Agent):
        self.particle_agent = p_agent;
        self.particle_best_agent = p_best_agent;

    def Get_Particle_Agent(self):
        return self.particle_best_agent;
    def Set_Particle_Agent(self, p_agent):
        self.particle_agent = p_agent;

    def Set_Particle_Best_Agent(self, p_best_agent):
        self.particle_best_agent = p_best_agent;
    def Get_Particle_Best_Agent(self):
        return self.particle_best_agent;

        
 