import Particle_Swarm_Optimizer_Original as PSOOG
import numpy as np
def problem_simple_xyz(solution_array):
    return (solution_array[0]**2 + solution_array[1]**2 + solution_array[2]**2);

if __name__ == "__main__":
    print(PSOOG.run_optimizer(
        p_total_iteration=100,
        p_total_population=30,
        bounds={"lower_bounds": np.array([0, 0, 0]), "upper_bounds": np.array([100, 100, 100])},
        problem=problem_simple_xyz
    ))
