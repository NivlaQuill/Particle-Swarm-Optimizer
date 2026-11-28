from particle import ClassParticle;
from particle import ClassAgent;
import numpy as np;
if __name__ == "__main__":
    pass;

def run_optimizer(p_total_iteration, p_total_population: int, bounds: dict, problem):
    # problem: Problem has the function has name (string), upper bounds (array), lower bounds (array).
    # first populate the agents;
    best_agent = ClassAgent.Agent(p_agent_id=-1, p_position=np.inf, p_agent_score=np.inf);
    final_rmse = np.inf;
    population = [];
    for i in range(p_total_population):
        
        random_Position = np.random.uniform(bounds["lower_bounds"], bounds["upper_bounds"]);
        tempAgent = ClassAgent.Agent(p_agent_id=i, p_position=random_Position, p_agent_score=np.inf);
        tempAgent.agent_score = problem(tempAgent.position)

        # population.append(tempAgent)
        classParticle = ClassParticle.Particle(p_agent=tempAgent, p_best_agent=tempAgent);
        population.append(classParticle)

    for t in range(p_total_iteration):
        for i in range(p_total_population):
            current_agent = population[i].Get_Particle_Agent();
            current_agent.agent_score = problem(current_agent.position);
            if current_agent.agent_score < population[i].Get_Particle_Best_Agent().agent_score:
                population[i].Set_Particle_Best_Agent(current_agent);
            if current_agent.agent_score < best_agent.agent_score:
                best_agent = current_agent;
                final_rmse = best_agent.agent_score;
        
    
        # Now, we assume that solution is required, right? so!
        
        
    return final_rmse
    
