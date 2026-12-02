from particle import ClassParticle;
from particle import ClassAgent;
import numpy as np;
if __name__ == "__main__":
    pass;

def update_best_agents(population, p_total_population, problem, best_agent):
    for i in range(p_total_population):
        current_agent = population[i].Get_Particle_Agent();
        current_agent.agent_score = problem(current_agent.position);
        if current_agent.agent_score < population[i].Get_Particle_Best_Agent().agent_score:
            population[i].Set_Particle_Best_Agent(current_agent);
        if current_agent.agent_score < best_agent.agent_score:
            best_agent = current_agent;
            # final_rmse = best_agent.agent_score;
    return best_agent

def Random_Population(bounds, problem, population, i):
    random_Position = np.random.uniform(bounds["lower_bounds"], bounds["upper_bounds"]);
    empty_velocity = np.zeros(random_Position.shape);
    tempAgent = ClassAgent.Agent(p_agent_id=i, p_position=random_Position, p_agent_score=np.inf);
    tempAgent.agent_score = problem(tempAgent.position)
    
        # population.append(tempAgent)
    classParticle = ClassParticle.Particle(p_agent=tempAgent, p_best_agent=tempAgent, p_velocity=empty_velocity);
    population.append(classParticle)
    
    
def run_optimizer(p_total_iteration, p_total_population: int, bounds: dict, problem):
    # problem: Problem has the function has name (string), upper bounds (array), lower bounds (array).
    # first populate the agents;
    best_agent = ClassAgent.Agent(p_agent_id=-1, p_position=np.inf, p_agent_score=np.inf);
    # final_rmse = np.inf;
    population = [];
    for i in range(p_total_population):
        
        Random_Population(bounds, problem, population, i)

    for t in range(p_total_iteration):
        best_agent = update_best_agents(
            population, p_total_population, problem, best_agent
        );

        for i in range(p_total_population):
            temp_position = ClassAgent.Agent(p_agent_id=-1, p_position=np.inf, p_agent_score=np.inf);
            current_agent = population[i].Get_Particle_Agent();
            current_position = current_agent.position;
            
            weight = (1.2) - (1.2-0.9) * (1/p_total_iteration) * t;
            acc_coeff = 2;
            
            particle_best_agent = population[i].Get_Particle_Best_Agent();
            global_best_agent = best_agent;
            
            new_velocity = (weight * population[i].Get_Particle_Velocity()) * ((acc_coeff * np.random.uniform(0,1))*(particle_best_agent.position - current_position) ) + ((acc_coeff * np.random.uniform(0,1))*(global_best_agent.position - current_position));
            new_position = np.clip(current_position + new_velocity, bounds["lower_bounds"], bounds["upper_bounds"]);
            population[i].Set_Particle_Velocity(new_velocity);
            
            # set the score of the particle
            population[i].Get_Particle_Agent().Set_Agent_Score(problem(population[i].Get_Particle_Agent().position));
            # cap the min max
            population[i].Get_Particle_Agent().Set_Position(new_position);
            
            population[i].agent_score = problem(population[i].Get_Particle_Agent().position);
            
    
        # Now, we assume that solution is required, right? so!
    return best_agent.agent_score, best_agent.position;  
    # return final_rmse

