import Particle_Swarm_Optimizer_Original as PSOOG

def problem_simple_xyz(solution_array):
    return (solution_array[0]**2 + solution_array[1]**2 + solution_array[2]**2);

if __name__ == "__main__":
    PSOOG.run_optimizer(
        p_total_iteration=100,
        p_total_population=30,
        bounds={"lower_bounds": np.array([-5, -5, -5]), "upper_bounds": np.array([5, 5, 5])},
        problem=problem_simple_xyz
    )