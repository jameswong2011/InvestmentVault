# [Quantum Under Test] DOE’s Eight Quantum Priorities: What Counts as a Useful Result?

Source: https://superpositionv.substack.com/p/quantum-under-test-does-eight-quantum
Date: 2026-10-09T13:18:50.437Z
Audience: everyone

Suppose a quantum computer estimates the electronic energy of a catalytic reaction intermediate more precisely than before. If the researcher wants to know which of two reaction pathways dominates, that number alone is not enough. The energies of other relevant structures are needed, along with the effects of the surrounding environment and temperature. The researcher still needs to establish which uncertainty the more precise calculation has reduced—and how much it improves the interpretation of the reaction.
The eight
Quantum Genesis Priority Applications
released by the U.S. Department of Energy (DOE) on October 8, 2026, offer an opportunity to make this question concrete. Spanning chemistry, materials, subatomic physics, and applied mathematics, the priorities are intended to assess the scientific relevance of fault-tolerant quantum computers, coordinate hardware, software, and domain research, and provide targets for comparison with state-of-the-art supercomputing methods. The announcement does not report that a quantum computer has already solved all eight or demonstrated a computational advantage.
Thanks for reading! Subscribe for free to receive new posts and support my work.
The question, then, should go beyond what can be run on a quantum computer:
For the same scientific question, what resources are required, end to end, to obtain a result that meets the necessary standards of accuracy and validation?
Answering it requires examining not just the operations inside a computation, but also preparation, measurement, the connection to classical computing, and the interpretation of the result.
Application Families, Not a Fixed Benchmark Suite
The “eight priorities” are not eight problems with fixed inputs and answers. The official document identifies application families that share computational structures and barriers. Its examples come from problem families that can be scaled, without specifying a uniform problem size or pass–fail threshold. An application’s name alone therefore does not determine how much computation a machine must perform to qualify.
The official categories and representative outputs can be summarized as follows. These outputs condense the document’s examples; they are not common acceptance criteria for every problem within a category.
1.A — Reaction mechanisms in complex chemical systems.
Relative energies, reaction barriers, pathways, and selectivity.
1.B — Reaction dynamics in complex chemical systems.
The time evolution of electrons and nuclei, and branching into different reaction products.
2.A — Equilibrium and ground states of quantum materials.
Ground-state energies, energy gaps, and properties of collective states.
2.B — Dynamics of materials out of equilibrium and in extreme environments.
Correlation functions, transport properties, and the energy lost by particles moving through matter.
3.A — Dynamics and thermalization of strongly interacting matter.
Particle-pair production, energy correlations, and transport coefficients.
3.B — High-density physics.
Indicators of phase transitions in low-dimensional quantum chromodynamics (QCD), and collective neutrino oscillations.
3.C — Nuclear structure and interactions.
Excitation energies, magnetic moments, and nuclear matrix elements relevant to decay processes.
4.A — Linear systems and partial differential equations.
Information extracted from solutions of linear systems, and fluid dynamics.
DOE’s quantum-computer development program, the Q Competition, also distinguishes demonstrations from computational advantage. Its funding notice separates demonstrations of computational subroutines on initial prototypes from demonstrations of complete scientific workflows on first-generation systems. In particular, the first-generation workflow demonstration need not operate at a classically intractable scale. Logical qubits and operational capability remain part of the evaluation. Hardware metrics have not been discarded; the ability to perform scientific work is being evaluated alongside them.
These claims require different kinds of evidence. Selection as a priority establishes relevance as a research target. Demonstrating a complete workflow requires evidence that preparation, execution, measurement, and post-processing work together. Claiming an advantage over classical computation requires comparison with an appropriate classical method under matched output and error requirements. Scientific usefulness depends on which uncertainties the result reduces or which new research it enables. Commercial viability requires a separate assessment of costs and demand.
This is not a single ladder that every project must climb in order. A small-scale workflow demonstration can contribute to methods and systems integration without showing computational advantage. Conversely, a speed advantage in a particular calculation may have limited application value if its output is not the answer a researcher needs.
The three cases below are not a ranking of the most promising applications. They illustrate three different evaluation problems: how error propagates into scientific judgment, how difficult the target observable is to compute, and what input and output cost.
1. Catalysis: From Energy Precision to Reaction Predictions
In priority 1.A, reaction mechanisms, the quantum computer’s role need not be to replace the calculation of an entire complex chemical system. One approach uses a quantum computer for the strongly correlated reaction center, while classical methods handle the surrounding structure and environment.
Reiher and colleagues’ FeMoco study (2017) is a representative example. Focusing on the reaction center of a nitrogen-fixing enzyme, it proposed a workflow that includes selecting structural and environmental models, constructing inputs through classical calculations, estimating electronic energies on a quantum computer, applying corrections for nuclear motion and temperature, and connecting the results to a reaction-rate model. It was a study of computational strategy and resources, not an experimental report that a quantum computer had solved the nitrogen-fixation reaction.
The promise of this approach should be distinguished from a general computational advantage. Reviewing ground-state quantum chemistry, Lee and colleagues (2023) found insufficient evidence for a generic exponential quantum advantage in the field. State preparation and the actual performance of classical algorithms must be considered together. That conclusion does not rule out practically useful computational advantages for particular problems.
Where, then, should the usefulness of a catalytic calculation be assessed? An evaluation principle follows from the workflow: first identify the error that the quantum calculation reduces. If the researcher needs to distinguish the relative stability of reaction pathways or their barriers, estimating an individual structure’s electronic energy more precisely is not the same as predicting the relative preference between pathways more reliably. An inadequate environmental model or an incorrect choice of relevant structures can leave the final interpretation highly uncertain even after the electronic-energy calculation improves.
This is where an error budget becomes necessary. Starting from the uncertainty acceptable in the final output, it determines how much error must be reduced in the model, the restricted computational space, algorithmic approximations, and repeated measurements. Rather than increasing numerical precision uniformly, it tracks how each source of error affects the final judgment.
Nor should errors all be added as though they were independent. If a common cause shifts the energies of two structures by the same amount, that error cancels in their energy difference. Errors that affect the structures differently, by contrast, can distort the pathway comparison. The evaluation target is not just the precision of each number, but the difference actually used and its uncertainty.
A useful result does not have to reverse a ranking of catalysts. Ruling out a competing reaction pathway, increasing confidence in an existing interpretation, or narrowing the conditions that need further experiments can also be contributions. What matters is showing how additional resources devoted to quantum computation reduce uncertainty in the final interpretation of the reaction.
2. Materials Dynamics: State Complexity and Observable Complexity
Priority 2.B, nonequilibrium materials, poses a different question. A researcher may want to know how charge and energy move after exposure to light or another external stimulus. What is needed is not a complete reconstruction of the quantum state, but particular physical quantities that describe this evolution. Quantities such as energy, correlation functions, and particle distributions are called observables.
For a problem with an initial state that is easy to prepare, it may be possible to reduce the burden of first finding a difficult ground state and concentrate resources on time evolution. But the difficulty of storing the complete quantum state classically does not, by itself, establish that the target observables are difficult to compute.
A follow-up study by Begušić and colleagues (2024) illustrates the distinction. The researchers used classical approximation methods to compute observables from a 127-qubit spin-dynamics experiment, reporting faster calculations and convergence beyond the experiment’s accuracy. Using sparse Pauli dynamics and tensor networks to represent relevant states or observable operators compactly has a different cost structure from storing the entire wavefunction explicitly. This result concerned a specific pre-fault-tolerant experiment and its observables.
The evaluation principle is to match the comparison to the output the researcher needs. If the target is a correlation function at a particular time, the classical benchmark should be an appropriate method for obtaining that correlation function at the same accuracy—not a calculation that fully reconstructs the quantum state.
If approximations are allowed on the quantum side, they should also be allowed on the classical side within the same scientifically acceptable error. Identifying the times or interaction regimes in which classical approximations cease to be reliable can then make the potential contribution of quantum computation more concrete. Selecting a candidate requires specifying not just problem size, but also the initial state, the physical time being simulated, the target observable, and the required accuracy.
3. Linear Systems and PDEs: Having a Solution and Reading It
Priority 4.A, linear systems and partial differential equations (PDEs), makes the cost of input and output more explicit.
Consider the HHL algorithm (2009) for solving a linear system, Ax = b. The algorithm proposed by Harrow, Hassidim, and Lloyd does not generally produce a classical list containing every component of the solution vector x. Instead, it prepares a normalized quantum state whose amplitudes are proportional to the solution, then estimates particular information from that state.
If a researcher needs a detailed velocity or pressure field across an entire spatial domain, the cost of outputting all those values cannot be excluded. If only a limited set of averages or selected quantities derived from the solution is needed, a different cost structure may be possible. Neither requirement is captured by simply saying that an algorithm “solves the equation.”
The algorithm’s input assumptions must also be distinguished from the cost of realizing them. HHL’s performance depends on efficient input-state preparation, access to the matrix, sparsity, and the condition number. The condition number describes the solution’s sensitivity to perturbations in the inputs or computational errors, and it also affects the algorithm’s cost. If preconditioning improves the problem, constructing and applying that preconditioner must be included in the comparison.
A small number of outputs is not sufficient on its own. In a study of nonlinear fluid dynamics published in
PRX Quantum
in September 2026, Jennings and colleagues analyzed costs from input preparation through computation and measurement. For particular observables and relatively loose error tolerances, they found that computational complexity could grow more slowly with Reynolds number than for the classical lattice Boltzmann algorithm used as the comparison. The Reynolds number measures the relative importance of inertia and viscosity in a fluid.
For that favorable growth rate to become a practical advantage, the computation may need to be large enough to offset additional overhead. At the same time, the required accuracy must be attainable for the chosen flow, initial conditions, resolution, and approximation settings. In the paper’s numerical analysis, convergence behavior differed across flow types. Rather than assuming a universal Reynolds-number ceiling, the relevant question is whether the conditions for convergence overlap with those in which a computational advantage remains.
The choice of observable also mattered. Extracting drag at a boundary incurred additional costs that some observables in the fluid’s interior could avoid. The study therefore identified a potential advantage in complexity scaling under particular conditions. That is distinct from demonstrating a shorter runtime at a particular problem size, or an advantage on an actual quantum device.
The starting point for this application family is the output required by the research question and the error it can tolerate. Even when the full solution is unnecessary, the information that is needed must actually be inexpensive to extract. If preserving an advantage requires a looser error tolerance, the resulting output must still answer the original scientific question. The decision turns on whether conditions favorable to computation overlap with conditions useful for research.
The Cost of One Circuit Run—and of One Scientific Result
Taken together, these cases reveal what lies between a circuit’s resource estimate and the full cost of obtaining a scientific result.
First, being able to represent a state is different from being able to prepare it. Kan and Symons’s resource-optimization study of the Hubbard model estimates the cost of energy estimation while leaving the preparation of an initial state with sufficient ground-state overlap outside its scope. It is an estimate for a subroutine, not the complete ground-state calculation. If overlap with the target state is small, preparation or repetition costs increase in ways that depend on the chosen algorithm.
Measurement can require repeating the preceding preparation and execution. For a simple average of independent measurements with the same variance, halving the statistical standard error requires four times as many measurements. When the state must be prepared and evolved again for every measurement, that repetition enters the total cost. Amplitude-estimation-based methods, such as those examined by Montanaro (2015), can improve how cost depends on accuracy, but the coherent operations and circuit resources they require must also be included. Both the repetition law for simple averaging and the benefits of improved estimation algorithms must be read with their conditions attached.
A scientific conclusion may also require calculations at multiple points. Comparing reaction pathways may require several structures; understanding material dynamics may require several times and conditions. The cost of obtaining a value at one point is different from the cost of the collection of calculations needed to support a conclusion. Inputs or validation data that can be reused across runs should count as an advantage, but initial setup costs and recurring execution costs should remain distinct.
The error-correction budget is connected to the scientific error budget, but they are not the same quantity. An energy-estimation error has units of energy; the probability that a circuit produces an incorrect result is a probability. They cannot simply be added. Requirements must be built around how circuit failures affect bias or uncertainty in the final estimate, and what detection and retry procedures are used. The fault-tolerant resource analysis by Beverland and colleagues (2022) likewise connects algorithmic error budgets to post-processing and the ability to verify results.
Translating logical resources into physical resources and time requires further assumptions. Qubit counts, the types and numbers of operations, and sequential circuit depth provide different information. Estimating runtime and physical-qubit requirements also requires specifying the error-correction approach and operation speeds. A reduction in logical operation count therefore cannot be read directly as an equivalent reduction in runtime.
These distinctions also appear in the DOE funding notice. On page 8,
hard operations
are operations needed for universal quantum computation that are costly to implement in the chosen error-correction scheme. DOE evaluates how many such operations can be completed reliably. “Hard” here does not mean a problem that is difficult for a classical computer. Page 34 asks application plans to estimate wall-clock time alongside counts of hard and easy operations. The work and time required to reach a scientific result are already part of the program’s evaluation structure.
Four Questions for the Next Quantum Announcement
The following four questions translate this discussion into a way to evaluate new announcements. They are not an official DOE scorecard, but a framework for examining the connection between a successful calculation and scientific usefulness.
Exactly which problem and output were addressed?
Identify the model, computational space, boundary conditions, input-access assumptions, and target observable. Problems with the same field label may still be different computational tasks.
How accurate—and how well validated—is the result?
Distinguish model uncertainty, algorithmic approximations, measurement statistics, and circuit failures. Ask whether numerical precision and confidence in the final interpretation have improved together.
What did it take to produce the result?
Include state preparation, operations, repeated measurements, classical pre- and post-processing, and validation. Separate measured resource use from estimates based on assumptions about future machines.
What was the comparison, and what did the research gain?
Compare with classical methods that satisfy the same output and error requirements. Evaluate speed and cost advantages separately from reduced uncertainty and an expanded scope of research.
Validation need not mean that a classical computer must be able to recompute the same answer in full. Instead, an evidence-building strategy can be tailored to the problem: comparisons at small scales and in known limits, convergence as computational spaces and approximation levels change, checks of conservation laws and symmetries, and comparisons with independent implementations or experiments.
No single check guarantees overall accuracy. A calculation can satisfy a conservation law while producing an incorrect value for an important observable, and two implementations may share the same model assumptions. The evidence should therefore make clear which errors each check can detect and what remains unverified.
Solving a model accurately and establishing that the model adequately describes reality are also separate questions. A precise solution to an effective model of an electronic system or a nucleus does not automatically include the physics left outside that model. Keeping this distinction intact allows progress in computational capability and progress in scientific explanation to be evaluated separately.
The Unit of a Useful Result
DOE describes Quantum Genesis as connecting quantum computing with high-performance computing, networks, and scientific facilities. That direction is consistent with asking where quantum resources belong within a scientific workflow, rather than whether a quantum computer will replace a supercomputer wholesale.
To identify problems among the eight priorities that may offer an advantage over classical computation, the unit of analysis should be a specific computational problem, not the name of a field. The full cost of preparing the required state and obtaining the target observable at the required accuracy must be compared with an appropriate classical method for obtaining the same result. Small-scale demonstrations can be assessed separately for their contributions to methods and integration. Explaining what each has established is more useful than treating one achievement as a proxy for another.
Return to the catalyst researcher at the beginning. Did the more precise energy value help distinguish competing reaction pathways, increase confidence in the existing interpretation, or narrow the conditions to investigate next? The precision of the number alone cannot establish that contribution. Conversely, a result that leaves the prevailing interpretation intact can still be meaningful if it reduces an uncertainty that had previously remained unresolved.
Across the other applications, the structure of the question is the same: identify the states that can now be distinguished more reliably, the predictions that have become more trustworthy, and the phenomena newly accessible to investigation. It is this connection between calculated numbers and scientific understanding that needs to be established across the eight priorities.
References
Official DOE Documents
U.S. Department of Energy (2026).
“DOE Announces Science Applications for Quantum Computing.” Office of Science, October 8, 2026.
Official announcement
U.S. Department of Energy (2026).
Quantum Genesis Priority Applications.
Official application framework covering eight priority application families across four scientific domains.
Official PDF
U.S. Department of Energy, Office of Science (2026).
The DOE Quantum Genesis Q Competition.
Request for Application DE-FOA-0003657, September 17, 2026. See p. 8 for performance metrics and p. 34 for scientific application resource estimates.
Official PDF
U.S. Department of Energy.
Quantum Genesis.
Official program overview, including its integration with high-performance computing, AI, and scientific user facilities.
Official website
Research Papers
Reiher, M., Wiebe, N., Svore, K. M., Wecker, D., & Troyer, M. (2017).
“Elucidating Reaction Mechanisms on Quantum Computers.”
Proceedings of the National Academy of Sciences
, 114(29), 7555–7560.
https://doi.org/10.1073/pnas.1619152114
Lee, S., et al. (2023).
“Evaluating the Evidence for Exponential Quantum Advantage in Ground-State Quantum Chemistry.”
Nature Communications
, 14, 1952.
https://doi.org/10.1038/s41467-023-37587-6
Begušić, T., Gray, J., & Chan, G. K.-L. (2024).
“Fast and Converged Classical Simulations of Evidence for the Utility of Quantum Computing Before Fault Tolerance.”
Science Advances
, 10(3), eadk4321.
https://doi.org/10.1126/sciadv.adk4321
Harrow, A. W., Hassidim, A., & Lloyd, S. (2009).
“Quantum Algorithm for Linear Systems of Equations.”
Physical Review Letters
, 103, 150502.
https://doi.org/10.1103/PhysRevLett.103.150502
Jennings, D., Korzekwa, K., Lostaglio, M., Ashworth, R., Marsili, E., & Rolston, S. (2026).
“End-to-End Quantum Algorithm for Nonlinear Fluid Dynamics with Bounded Quantum Advantage.”
PRX Quantum
, 7, 033060. Published September 18, 2026.
https://doi.org/10.1103/xysy-q3fp
Kan, A., & Symons, B. C. B. (2025).
“Resource-Optimized Fault-Tolerant Simulation of the Fermi-Hubbard Model and High-Temperature Superconductor Models.”
npj Quantum Information
, 11, 138.
https://doi.org/10.1038/s41534-025-01091-0
Montanaro, A. (2015).
“Quantum Speedup of Monte Carlo Methods.”
Proceedings of the Royal Society A
, 471(2181), 20150301.
https://doi.org/10.1098/rspa.2015.0301
Beverland, M. E., et al. (2022).
“Assessing Requirements to Scale to Practical Quantum Advantage.”
arXiv
preprint, arXiv:2211.07629.
https://arxiv.org/abs/2211.07629
Thanks for reading! Subscribe for free to receive new posts and support my work.
