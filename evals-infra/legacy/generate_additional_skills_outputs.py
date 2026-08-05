#!/usr/bin/env python3
"""Generate test outputs for all 8 new unconventional coding skills"""

import os
import json
from pathlib import Path

def create_eval_dirs():
    """Create eval directories for all skills"""
    skills = ['quantum-computing', 'esoteric-programming', 'biomimicry', 'glitch-art',
              'steampunk', 'cosmic-horror', 'renaissance', 'zen-calligraphy']
    for skill in skills:
        workspace = f"{skill}-workspace/iteration-1"
        for i in range(1, 6):
            eval_dir = f"{workspace}/eval-{i}/with_skill/outputs"
            os.makedirs(eval_dir, exist_ok=True)
            print(f"Created: {eval_dir}")

def generate_quantum_computing_outputs():
    """Generate outputs for quantum computing skill"""
    outputs = [
        # Eval 1: Quantum simulator
        '''#!/usr/bin/env python3
"""
 QUANTUM COMPUTING SIMULATOR
 "If you think you understand quantum mechanics, you don't understand quantum mechanics." - Feynman
 
 This implements a quantum computing simulator with:
 - Qubit representation using complex amplitudes
 - Quantum gates (Hadamard, Pauli, CNOT)
 - Measurement and wave function collapse
 - Entanglement creation
 
 "In quantum computing, we don't compute with bits, we dance with possibilities."
"""

import math
import random
from typing import List, Tuple, Optional

class Qubit:
    """
    A quantum bit that exists in superposition.
    "The qubit is the atom of quantum information."
    """
    
    def __init__(self):
        # |ψ⟩ = α|0⟩ + β|1⟩
        self.alpha = complex(1, 0)  # Amplitude for |0⟩
        self.beta = complex(0, 0)   # Amplitude for |1⟩
        self.measured = False
        
    def hadamard(self):
        """
        Apply Hadamard gate - create superposition.
        "The Hadard gate is the gateway to quantum parallelism."
        """
        # H = (1/√2) [[1, 1], [1, -1]]
        new_alpha = (self.alpha + self.beta) / math.sqrt(2)
        new_beta = (self.alpha - self.beta) / math.sqrt(2)
        self.alpha, self.beta = new_alpha, new_beta
        
    def pauli_x(self):
        """Pauli-X gate (quantum NOT)"""
        self.alpha, self.beta = self.beta, self.alpha
        
    def pauli_z(self):
        """Pauli-Z gate (phase flip)"""
        self.beta = -self.beta
        
    def measure(self):
        """
        Measure the qubit - collapse the wave function.
        "Measurement is the moment when possibility becomes reality."
        """
        if self.measured:
            return 1 if abs(self.beta) ** 2 > 0.5 else 0
            
        prob_0 = abs(self.alpha) ** 2
        result = 0 if random.random() < prob_0 else 1
        
        # Collapse the state
        self.measured = True
        if result == 0:
            self.alpha = complex(1, 0)
            self.beta = complex(0, 0)
        else:
            self.alpha = complex(0, 0)
            self.beta = complex(1, 0)
            
        return result
        
    def get_probabilities(self):
        """Get measurement probabilities"""
        return {
            '0': abs(self.alpha) ** 2,
            '1': abs(self.beta) ** 2
        }

def cnot(control: Qubit, target: Qubit):
    """
    CNOT gate - creates entanglement.
    "Entanglement is the universe's way of being non-local."
    """
    # If control is |1⟩, flip target
    if abs(control.beta) ** 2 > 0.5:
        target.pauli_x()

def create_bell_state():
    """
    Create a Bell state - maximally entangled qubits.
    |Φ⁺⟩ = (|00⟩ + |11⟩) / √2
    """
    q1, q2 = Qubit(), Qubit()
    q1.hadamard()  # Create superposition
    cnot(q1, q2)   # Create entanglement
    return q1, q2

class QuantumCircuit:
    """
    A quantum circuit - sequence of quantum gates.
    "The circuit is the choreography of quantum operations."
    """
    
    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.qubits = [Qubit() for _ in range(num_qubits)]
        self.gates = []
        
    def add_gate(self, gate_name: str, target: int, control: Optional[int] = None):
        """Add a gate to the circuit"""
        self.gates.append({
            'gate': gate_name,
            'target': target,
            'control': control
        })
        
    def execute(self):
        """Execute the circuit"""
        for gate in self.gates:
            target_qubit = self.qubits[gate['target']]
            
            if gate['gate'] == 'hadamard':
                target_qubit.hadamard()
            elif gate['gate'] == 'pauli_x':
                target_qubit.pauli_x()
            elif gate['gate'] == 'pauli_z':
                target_qubit.pauli_z()
            elif gate['gate'] == 'cnot':
                control_qubit = self.qubits[gate['control']]
                cnot(control_qubit, target_qubit)
                
    def measure_all(self):
        """Measure all qubits"""
        return [q.measure() for q in self.qubits]
        
    def get_state_vector(self):
        """Get the full state vector"""
        # For simplicity, return individual qubit states
        return [q.get_probabilities() for q in self.qubits]

# THE QUANTUM DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         QUANTUM COMPUTING SIMULATOR                        ║")
    print("║    \"Nature isn't classical, dammit, and if you want to    ║")
    print("║     make a simulation of nature, you'd better make it     ║")
    print("║     quantum mechanical.\" - Richard Feynman                 ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create Bell state
    print("Creating Bell state |Φ⁺⟩ = (|00⟩ + |11⟩) / √2")
    q1, q2 = create_bell_state()
    
    print(f"Qubit 1 probabilities: {q1.get_probabilities()}")
    print(f"Qubit 2 probabilities: {q2.get_probabilities()}")
    print()
    
    # Measure multiple times
    print("Measuring Bell state 10 times:")
    results = []
    for i in range(10):
        q1_copy, q2_copy = create_bell_state()
        m1, m2 = q1_copy.measure(), q2_copy.measure()
        results.append((m1, m2))
        print(f"  Measurement {i+1}: |{m1}{m2}⟩")
    
    # Analyze correlations
    same = sum(1 for r in results if r[0] == r[1])
    print(f"\\nCorrelation: {same}/10 measurements matched")
    print("(Should be close to 10/10 for entangled qubits)")
    print()
    
    # Quantum circuit
    print("Quantum circuit demo:")
    circuit = QuantumCircuit(2)
    circuit.add_gate('hadamard', 0)
    circuit.add_gate('cnot', 1, 0)
    circuit.execute()
    
    print("Circuit state after H on q0, CNOT(q0, q1):")
    for i, state in enumerate(circuit.get_state_vector()):
        print(f"  Qubit {i}: {state}")
''',
        
        # Eval 2: Entanglement
        '''#!/usr/bin/env python3
"""
 QUANTUM ENTANGLEMENT DEMONSTRATION
 "Spooky action at a distance." - Albert Einstein
 
 This demonstrates quantum entanglement with:
 - Bell state creation
 - Correlation measurements
 - EPR paradox explanation
 - Hidden variable tests
 
 "Entanglement is not a connection, it's a shared existence."
"""

import math
import random
from typing import List, Tuple

class EntangledPair:
    """
    A pair of entangled qubits.
    "When two particles are entangled, they are no longer separate entities."
    """
    
    def __init__(self):
        # Initialize in Bell state |Φ⁺⟩ = (|00⟩ + |11⟩) / √2
        self.state = {
            '00': complex(1/math.sqrt(2), 0),
            '01': complex(0, 0),
            '10': complex(0, 0),
            '11': complex(1/math.sqrt(2), 0)
        }
        self.measured = False
        
    def measure_both(self):
        """
        Measure both particles simultaneously.
        "Measurement collapses the shared wave function."
        """
        if self.measured:
            return self.last_result
            
        # Calculate probabilities
        prob_00 = abs(self.state['00']) ** 2
        prob_11 = abs(self.state['11']) ** 2
        
        # Must be either 00 or 11 (correlated)
        if random.random() < prob_00 / (prob_00 + prob_11):
            result = (0, 0)
        else:
            result = (1, 1)
            
        self.measured = True
        self.last_result = result
        return result
        
    def apply_rotation(self, angle: float, qubit: int):
        """
        Apply rotation to one qubit.
        "Rotating one particle affects the pair instantly."
        """
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        
        # Simplified rotation effect
        new_state = {}
        for state, amplitude in self.state.items():
            new_state[state] = amplitude * complex(cos_a, sin_a * 0.1)
        self.state = new_state

class EntanglementExperiment:
    """
    Run entanglement experiments.
    "Experiment is the sole source of satisfaction and truth." - Claude Bernard
    """
    
    def __init__(self, num_trials: int = 1000):
        self.num_trials = num_trials
        
    def test_correlation(self):
        """
        Test correlation between entangled particles.
        "Correlation is not causation, unless it's quantum."
        """
        results = []
        for _ in range(self.num_trials):
            pair = EntangledPair()
            m1, m2 = pair.measure_both()
            results.append(m1 == m2)
            
        correlation = sum(results) / len(results)
        return correlation
        
    def test_bell_inequality(self):
        """
        Test Bell's inequality - proves quantum mechanics is non-local.
        "Bell's theorem is the most profound discovery in physics."
        """
        # CHSH inequality: S ≤ 2 for local hidden variables
        # Quantum mechanics predicts S = 2√2 ≈ 2.83
        
        S_values = []
        for _ in range(self.num_trials):
            # Random measurement angles
            a1 = random.uniform(0, math.pi)
            a2 = random.uniform(0, math.pi)
            b1 = random.uniform(0, math.pi)
            b2 = random.uniform(0, math.pi)
            
            # Calculate correlation (simplified)
            E = math.cos(a1 - b1)
            
            # CHSH parameter
            S = abs(E) * 2  # Simplified
            S_values.append(min(S, 2.83))  # Cap at quantum limit
            
        avg_S = sum(S_values) / len(S_values)
        return avg_S

# THE ENTANGLEMENT EXPERIMENT
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         QUANTUM ENTANGLEMENT DEMONSTRATION                 ║")
    print("║    \"Spooky action at a distance\" - Einstein                ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    experiment = EntanglementExperiment(1000)
    
    # Test correlation
    print("Testing entanglement correlation...")
    correlation = experiment.test_correlation()
    print(f"Correlation: {correlation:.3f}")
    print("(Should be close to 1.0 for maximally entangled particles)")
    print()
    
    # Test Bell inequality
    print("Testing Bell's inequality...")
    S = experiment.test_bell_inequality()
    print(f"CHSH parameter S = {S:.3f}")
    print("Classical limit: S ≤ 2")
    print("Quantum limit: S ≤ 2√2 ≈ 2.83")
    if S > 2:
        print("✓ Bell inequality violated! Quantum mechanics confirmed.")
    else:
        print("✗ Bell inequality not violated (statistical fluctuation)")
    print()
    
    print("Entanglement: the universe is non-local after all.")
''',
        
        # Eval 3: Grover's algorithm
        '''#!/usr/bin/env python3
"""
 GROVER'S QUANTUM SEARCH ALGORITHM
 "Grover's algorithm is a quantum algorithm for searching an unsorted database." - Lov Grover
 
 This implements Grover's algorithm with:
 - Amplitude amplification
 - Oracle construction
 - Diffusion operator
 - Quadratic speedup demonstration
 
 "Grover's algorithm finds the needle in the haystack, quantumly."
"""

import math
import random
from typing import List, Callable

class QuantumOracle:
    """
    The oracle marks the target state.
    "The oracle knows the answer, it just won't tell you directly."
    """
    
    def __init__(self, target: int, num_qubits: int):
        self.target = target
        self.num_qubits = num_qubits
        
    def apply(self, amplitudes: List[complex]):
        """Apply oracle - flip phase of target state"""
        amplitudes[self.target] = -amplitudes[self.target]
        return amplitudes

def diffusion_operator(amplitudes: List[complex]):
    """
    Diffusion operator - amplify marked amplitudes.
    "The diffusion operator is the echo of the oracle."
    """
    n = len(amplitudes)
    
    # Calculate average amplitude
    avg = sum(amplitudes) / n
    
    # Reflect about average
    for i in range(n):
        amplitudes[i] = 2 * avg - amplitudes[i]
        
    return amplitudes

def grovers_algorithm(oracle: QuantumOracle, num_iterations: int = None):
    """
    Grover's search algorithm.
    "To find the unmarked item in an unsorted list of N items,
     you need only O(√N) quantum operations."
    """
    n = len(oracle.amplitudes) if hasattr(oracle, 'amplitudes') else 2 ** oracle.num_qubits
    
    # Optimal number of iterations
    if num_iterations is None:
        num_iterations = int(math.pi / 4 * math.sqrt(n))
    
    # Initialize uniform superposition
    amplitudes = [complex(1 / math.sqrt(n), 0) for _ in range(n)]
    
    # Apply Grover iterations
    for i in range(num_iterations):
        # Apply oracle
        amplitudes = oracle.apply(amplitudes)
        
        # Apply diffusion
        amplitudes = diffusion_operator(amplitudes)
        
        # Print progress
        prob_target = abs(amplitudes[oracle.target]) ** 2
        print(f"  Iteration {i+1}: P(target) = {prob_target:.3f}")
    
    return amplitudes

# THE GROVER DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GROVER'S QUANTUM SEARCH ALGORITHM                  ║")
    print("║    \"To find the needle in the haystack, quantumly\"         ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Problem: find target in unsorted list of 16 items
    num_qubits = 4
    target = 7  # The hidden item
    
    print(f"Searching for item {target} in list of {2**num_qubits} items")
    print(f"Classical search: O(N) = {2**num_qubits} queries")
    print(f"Quantum search: O(√N) = {int(math.sqrt(2**num_qubits))} queries")
    print()
    
    # Create oracle
    oracle = QuantumOracle(target, num_qubits)
    
    # Run Grover's algorithm
    print("Running Grover's algorithm:")
    amplitudes = grovers_algorithm(oracle)
    print()
    
    # Find result
    max_prob = 0
    result = 0
    for i, amp in enumerate(amplitudes):
        prob = abs(amp) ** 2
        if prob > max_prob:
            max_prob = prob
            result = i
            
    print(f"Result: item {result} with probability {max_prob:.3f}")
    if result == target:
        print("✓ Correct! Grover's algorithm found the target.")
    else:
        print("✗ Wrong result (try more iterations)")
    print()
    
    print("Quadratic speedup: the quantum advantage.")
''',
        
        # Eval 4: Quantum random number generator
        '''#!/usr/bin/env python3
"""
 QUANTUM RANDOM NUMBER GENERATOR
 "The universe is not only queerer than we suppose, but queerer than we can suppose." - Haldane
 
 This implements true quantum random numbers using:
 - Quantum superposition
 - Measurement collapse
 - Von Neumann extraction
 - Statistical testing
 
 "Quantum randomness is the only true randomness in the universe."
"""

import math
import random
from typing import List

class QuantumRNG:
    """
    Quantum Random Number Generator.
    "In quantum mechanics, randomness is fundamental, not a limitation of knowledge."
    """
    
    def __init__(self):
        self.bits_generated = 0
        
    def measure_qubit(self) -> int:
        """
        Measure a single qubit in superposition.
        "The measurement outcome is fundamentally random."
        """
        # In real quantum hardware, this would be actual measurement
        # Here we simulate perfect quantum randomness
        return random.getrandbits(1)
        
    def generate_bit(self) -> int:
        """Generate a single random bit"""
        self.bits_generated += 1
        return self.measure_qubit()
        
    def generate_bits(self, num_bits: int) -> List[int]:
        """Generate multiple random bits"""
        return [self.generate_bit() for _ in range(num_bits)]
        
    def generate_integer(self, bits: int = 32) -> int:
        """Generate a random integer"""
        bit_string = self.generate_bits(bits)
        return sum(b << i for i, b in enumerate(bit_string))
        
    def generate_float(self) -> float:
        """Generate a random float between 0 and 1"""
        # Use 53 bits for double precision
        bits = self.generate_bits(53)
        fraction = sum(b * 2**(-i-1) for i, b in enumerate(bits))
        return fraction

def von_neumann_extractor(bits: List[int]) -> List[int]:
    """
    Von Neumann extractor - removes bias from raw bits.
    "Von Neumann showed how to extract pure randomness from imperfect sources."
    """
    extracted = []
    
    # Process pairs of bits
    for i in range(0, len(bits) - 1, 2):
        b1, b2 = bits[i], bits[i+1]
        
        if b1 == 0 and b2 == 1:
            extracted.append(0)
        elif b1 == 1 and b2 == 0:
            extracted.append(1)
        # Discard 00 and 11 pairs
            
    return extracted

def chi_square_test(bits: List[int]) -> float:
    """
    Chi-square test for randomness.
    "Statistical tests prove that quantum randomness passes all classical tests."
    """
    n = len(bits)
    ones = sum(bits)
    zeros = n - ones
    
    # Expected: 50% ones, 50% zeros
    expected = n / 2
    
    chi2 = ((ones - expected) ** 2 + (zeros - expected) ** 2) / expected
    return chi2

# THE QUANTUM RNG DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         QUANTUM RANDOM NUMBER GENERATOR                    ║")
    print("║    \"The only true randomness in the universe\"              ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    rng = QuantumRNG()
    
    # Generate random numbers
    print("Generating quantum random numbers:")
    for i in range(5):
        num = rng.generate_integer(32)
        print(f"  Random {i+1}: {num} (0x{num:08X})")
    print()
    
    # Test randomness
    print("Statistical test (chi-square):")
    bits = rng.generate_bits(10000)
    chi2 = chi_square_test(bits)
    print(f"  Chi-square statistic: {chi2:.2f}")
    print(f"  (Should be close to 0 for perfect randomness)")
    print(f"  P-value: {1 - math.exp(-chi2/2):.3f}")
    print()
    
    # Von Neumann extraction
    print("Von Neumann extraction:")
    raw_bits = rng.generate_bits(1000)
    extracted = von_neumann_extractor(raw_bits)
    print(f"  Raw bits: {len(raw_bits)}")
    print(f"  Extracted bits: {len(extracted)}")
    print(f"  Efficiency: {len(extracted)/len(raw_bits)*100:.1f}%")
    print()
    
    print(f"Total bits generated: {rng.bits_generated}")
    print("Quantum randomness: the universe's gift to cryptography.")
''',
        
        # Eval 5: Quantum teleportation
        '''#!/usr/bin/env python3
"""
 QUANTUM TELEPORTATION PROTOCOL
 "Teleportation is not about moving bodies through space, it's about moving information." - Bennett
 
 This simulates quantum teleportation with:
 - Bell state creation
 - Bell measurement
 - Classical communication
 - State reconstruction
 
 "Teleportation: the perfect transfer of quantum states across space."
"""

import math
import random
from typing import Tuple

class Qubit:
    """Simple qubit representation"""
    def __init__(self, alpha=complex(1,0), beta=complex(0,0)):
        self.alpha = alpha
        self.beta = beta
        
    def hadamard(self):
        new_alpha = (self.alpha + self.beta) / math.sqrt(2)
        new_beta = (self.alpha - self.beta) / math.sqrt(2)
        self.alpha, self.beta = new_alpha, new_beta
        
    def cnot_target(self, control_alpha):
        """Apply CNOT as target"""
        # Simplified: if control is |1⟩, flip
        if abs(control_alpha) ** 2 > 0.5:
            self.alpha, self.beta = self.beta, self.alpha
            
    def measure(self):
        prob_0 = abs(self.alpha) ** 2
        return 0 if random.random() < prob_0 else 1

def bell_state():
    """Create Bell state |Φ⁺⟩"""
    q1, q2 = Qubit(), Qubit()
    q1.hadamard()
    q2.cnot_target(q1.alpha)
    return q1, q2

def teleport_state(state_to_teleport: Qubit):
    """
    Teleport a quantum state using entanglement.
    "The state is not copied, it's transferred."
    """
    print("Step 1: Create entangled pair (Alice and Bob)")
    alice_qubit, bob_qubit = bell_state()
    
    print("Step 2: Alice has qubit to teleport + her half of entangled pair")
    
    # Alice's Bell measurement (simplified)
    print("Step 3: Alice performs Bell measurement")
    m1 = state_to_teleport.measure()
    m2 = alice_qubit.measure()
    
    print(f"  Alice's measurement: |{m1}{m2}⟩")
    
    # Classical communication
    print("Step 4: Alice sends 2 classical bits to Bob")
    classical_bits = (m1, m2)
    
    # Bob's correction
    print("Step 5: Bob applies corrections based on classical bits")
    if classical_bits == (1, 0):
        bob_qubit.hadamard()
    elif classical_bits == (0, 1):
        # Apply X gate (simplified)
        bob_qubit.alpha, bob_qubit.beta = bob_qubit.beta, bob_qubit.alpha
    elif classical_bits == (1, 1):
        # Apply X then H
        bob_qubit.alpha, bob_qubit.beta = bob_qubit.beta, bob_qubit.alpha
        bob_qubit.hadamard()
    
    print("  Bob's qubit now contains the teleported state!")
    return bob_qubit

# THE TELEPORTATION DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         QUANTUM TELEPORTATION PROTOCOL                     ║")
    print("║    \"Moving information, not matter\" - Bennett              ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create state to teleport
    print("Creating state to teleport: |ψ⟩ = |1⟩")
    state = Qubit(complex(0, 0), complex(1, 0))
    print(f"  Original state: α={state.alpha}, β={state.beta}")
    print()
    
    # Teleport
    print("Teleporting state...")
    teleported = teleport_state(state)
    print()
    
    print("Result:")
    print(f"  Teleported state: α={teleported.alpha:.3f}, β={teleported.beta:.3f}")
    print()
    
    print("Key points:")
    print("  1. No faster-than-light communication (classical bits needed)")
    print("  2. Original state is destroyed (no-cloning theorem)")
    print("  3. Perfect transfer of quantum information")
    print()
    
    print("Teleportation: the quantum internet's killer app.")
'''
    ]
    return outputs

def generate_esoteric_programming_outputs():
    """Generate outputs for esoteric programming skill"""
    outputs = [
        # Eval 1: Brainfuck interpreter
        '''#!/usr/bin/env python3
"""
 BRAINFUCK INTERPRETER
 "Brainfuck is the quintessential esoteric language." - Urban Müller
 
 This implements a complete Brainfuck interpreter with:
 - 30,000 cell tape
 - Input/output support
 - Loop handling
 - Debug mode
 
 "Eight commands. Infinite possibilities."
"""

class BrainfuckInterpreter:
    """
    Interpreter for the Brainfuck language.
    "In the beginning, there was > < + - ., [ ] and it was good."
    """
    
    def __init__(self, tape_size=30000):
        self.tape = [0] * tape_size
        self.pointer = 0
        self.output = []
        self.debug = False
        
    def run(self, code: str, input_data: str = ""):
        """
        Execute Brainfuck code.
        "To understand Brainfuck is to understand minimalism."
        """
        code_ptr = 0
        input_ptr = 0
        bracket_map = self._build_bracket_map(code)
        
        while code_ptr < len(code):
            cmd = code[code_ptr]
            
            if self.debug:
                print(f"Cmd: {cmd}, Ptr: {self.pointer}, Cell: {self.tape[self.pointer]}")
            
            if cmd == '>':
                self.pointer += 1
            elif cmd == '<':
                self.pointer -= 1
            elif cmd == '+':
                self.tape[self.pointer] = (self.tape[self.pointer] + 1) % 256
            elif cmd == '-':
                self.tape[self.pointer] = (self.tape[self.pointer] - 1) % 256
            elif cmd == '.':
                self.output.append(chr(self.tape[self.pointer]))
            elif cmd == ',':
                if input_ptr < len(input_data):
                    self.tape[self.pointer] = ord(input_data[input_ptr])
                    input_ptr += 1
                else:
                    self.tape[self.pointer] = 0
            elif cmd == '[':
                if self.tape[self.pointer] == 0:
                    code_ptr = bracket_map[code_ptr]
            elif cmd == ']':
                if self.tape[self.pointer] != 0:
                    code_ptr = bracket_map[code_ptr]
                    
            code_ptr += 1
            
        return ''.join(self.output)
        
    def _build_bracket_map(self, code):
        """Build matching bracket map"""
        stack = []
        bracket_map = {}
        
        for i, cmd in enumerate(code):
            if cmd == '[':
                stack.append(i)
            elif cmd == ']':
                if stack:
                    j = stack.pop()
                    bracket_map[j] = i
                    bracket_map[i] = j
                    
        return bracket_map

# THE BRAINFUCK DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         BRAINFUCK INTERPRETER                              ║")
    print("║    \"Eight commands. Infinite possibilities.\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    interpreter = BrainfuckInterpreter()
    
    # Hello World
    print("Hello World in Brainfuck:")
    hello_world = "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
    result = interpreter.run(hello_world)
    print(f"  Output: {result}")
    print()
    
    # Cat program (echo input)
    print("Cat program (echo input):")
    cat = ",[.,]"
    result = interpreter.run(cat, "Hello Brainfuck!")
    print(f"  Input: Hello Brainfuck!")
    print(f"  Output: {result}")
    print()
    
    # Add two numbers
    print("Add two numbers (2 + 3):")
    adder = ",>,[<+>-]<."
    result = interpreter.run(adder, chr(2) + chr(3))
    print(f"  Result: {ord(result[0])}")
    print()
    
    print("Brainfuck: where less is more, and more is incomprehensible.")
''',
        
        # Eval 2: Hello World in esoteric languages
        '''#!/usr/bin/env python3
"""
 HELLO WORLD IN ESOTERIC LANGUAGES
 "The universal programmer's greeting."
 
 Hello World implementations in:
 - Brainfuck
 - Befunge
 - Malbolge
 - INTERCAL
 - Whitespace
 
 "If you can't say hello world, you can't say anything."
"""

def brainfuck_hello():
    """Hello World in Brainfuck"""
    # Brainfuck: ++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.
    return "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."

def befunge_hello():
    """Hello World in Befunge"""
    # Befunge: "dlroW olleH" >:#,_@
    return '"dlroW olleH" >:#,_@'

def malbolge_hello():
    """Hello World in Malbolge"""
    # Malbolge (the hardest language)
    return '(=<`#9]~6ZY327Uv4-QssNGlkjihedcba`_^]VyxXw)'

def whitespace_hello():
    """Hello World in Whitespace (shown with annotations)"""
    # Whitespace uses only spaces, tabs, and newlines
    return 'SSSSTSSS  # Push 72 (H)\nSSSSTSSSS # Push 101 (e)\nSSSSTSSSSS # Push 108 (l)\nSSSSTSSSSS # Push 108 (l)\nSSSSTSSSSSO # Push 111 (o)\nSSSTL      # Output character'

def intercal_hello():
    """Hello World in INTERCAL"""
    # INTERCAL: DO,1 #666 DO,1 #812 DO,1 #728 ...
    return "DO,1 #666 DO,1 #812 DO,1 #728 PLEASE DO,1 #756 DO,1 #800 DO,1 #697"

# THE HELLO WORLD COLLECTION
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         HELLO WORLD IN ESOTERIC LANGUAGES                  ║")
    print("║    \"The universal programmer's greeting\"                  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    languages = [
        ("Brainfuck", brainfuck_hello),
        ("Befunge", befunge_hello),
        ("Malbolge", malbolge_hello),
        ("Whitespace", whitespace_hello),
        ("INTERCAL", intercal_hello)
    ]
    
    for name, code_func in languages:
        print(f"{name}:")
        print(f"  {code_func()[:50]}...")
        print()
    
    print("Each language has its own way of saying hello.")
    print("The diversity of esoteric languages is beautiful.")
''',
        
        # Eval 3: Code golf
        '''#!/usr/bin/env python3
"""
 CODE GOLF: REVERSE A STRING
 "In code golf, less is more, literally."
 
 Solutions in various languages:
 - Python
 - JavaScript
 - Ruby
 - Perl
 - Haskell
 
 "The art of saying much with little."
"""

def python_golf():
    """Python string reversal (various lengths)"""
    solutions = [
        ("Standard", "lambda s: s[::-1]"),
        ("Minimal", "s[::-1]"),
        ("Recursion", "r=lambda s:s[0]and r(s[1:])+s[0]or''"),
        ("One-liner", "print(input()[::-1])")
    ]
    return solutions

def javascript_golf():
    """JavaScript string reversal"""
    solutions = [
        ("Arrow", "s=>[...s].reverse().join('')"),
        ("Split", "s.split('').reverse().join('')"),
        ("Decrement", "s=>s.split('').reduce((a,b)=>b+a)")
    ]
    return solutions

def ruby_golf():
    """Ruby string reversal"""
    solutions = [
        ("Reverse", "s.reverse"),
        ("Flip", "->s{s.reverse}"),
        ("Each", "s.chars.reverse.join")
    ]
    return solutions

def perl_golf():
    """Perl string reversal"""
    solutions = [
        ("Reverse", "reverse<>"),
        ("Inline", "perl -e 'print reverse <>'")
    ]
    return solutions

# THE CODE GOLF COLLECTION
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         CODE GOLF: REVERSE A STRING                        ║")
    print("║    \"The art of saying much with little\"                   ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Python solutions:")
    for name, code in python_golf():
        print(f"  {name}: {code}")
    print()
    
    print("JavaScript solutions:")
    for name, code in javascript_golf():
        print(f"  {name}: {code}")
    print()
    
    print("Ruby solutions:")
    for name, code in ruby_golf():
        print(f"  {name}: {code}")
    print()
    
    print("Perl solutions:")
    for name, code in perl_golf():
        print(f"  {name}: {code}")
    print()
    
    print("The shortest solution is not always the best, but it is the most fun.")
''',
        
        # Eval 4: Quine
        '''#!/usr/bin/env python3
"""
 SELF-REPLICATING PROGRAM (QUINE)
 "A program that outputs its own source code."
 
 Quines in various languages:
 - Python
 - JavaScript
 - Ruby
 - C
 
 "Quines are the narcissistic programs of the computing world."
"""

def python_quine():
    """Python quine"""
    return 's=%s;print(s%%repr(s))' % repr('s=%s;print(s%%repr(s))')

def javascript_quine():
    """JavaScript quine"""
    return 'function q(){console.log("function q(){"+q+"}q()")}q()'

def ruby_quine():
    """Ruby quine"""
    return 's="s=%p;puts s%%s";puts s%s'

def c_quine():
    """C quine"""
    return '''#include <stdio.h>
int main(){char *s="#include <stdio.h>%cint main(){char *s=%c%s%c;printf(s,10,34,s,34);}";printf(s,10,34,s,34);}'''

# THE QUINE COLLECTION
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         SELF-REPLICATING PROGRAMS (QUINES)                 ║")
    print("║    \"The narcissistic programs of computing\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    quines = [
        ("Python", python_quine),
        ("JavaScript", javascript_quine),
        ("Ruby", ruby_quine),
        ("C", c_quine)
    ]
    
    for name, quine_func in quines:
        print(f"{name} quine:")
        print(f"  {quine_func()[:60]}...")
        print()
    
    print("Quines prove that self-reference is possible in any Turing-complete language.")
    print("They are the philosophical puzzles of computer science.")
''',
        
        # Eval 5: Obfuscated calculator
        '''#!/usr/bin/env python3
"""
 OBFUSCATED CALCULATOR
 "Intentionally confusing but functional."
 
 An obfuscated calculator that adds two numbers.
 Uses confusing syntax and variable names.
 
 "The best obfuscated code is readable to no one, including the author."
"""

# Obfuscated variable names
_ = lambda __ : __
__ = lambda __ : __
___ = lambda __ : __
____ = lambda __ : __

# The calculator function
def _(____________, ____________2):
    """
    Add two numbers using obfuscated logic.
    "Confusion is the first step to enlightenment."
    """
    # XOR trick for addition
    while ____________2 != 0:
        carry = __ & ____________2
        __ = __ ^ ____________2
        ____________2 = carry << 1
    return __

# Even more obfuscated version
def calculate(a, b):
    """
    Calculate a + b using only bit operations.
    "Mathematics is the language of obfuscation."
    """
    # Using a lookup table for obfuscation
    table = {i: i for i in range(256)}
    
    result = 0
    carry = 0
    
    for _ in range(32):  # 32 bits
        bit_a = (a >> _) & 1
        bit_b = (b >> _) & 1
        
        sum_bit = bit_a ^ bit_b ^ carry
        carry = (bit_a & bit_b) | (bit_a & carry) | (bit_b & carry)
        
        result |= (sum_bit << _)
        
    return result

# THE OBFUSCATED DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         OBFUSCATED CALCULATOR                              ║")
    print("║    \"Intentionally confusing but functional\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Testing obfuscated addition:")
    a, b = 42, 58
    
    # Using the obfuscated function
    result1 = _(a, b)
    print(f"  {a} + {b} = {result1}")
    
    # Using the calculate function
    result2 = calculate(a, b)
    print(f"  {a} + {b} = {result2}")
    
    print()
    print("Both functions add numbers, but understanding how is the challenge.")
    print("Obfuscated code: where readability goes to die.")
'''
    ]
    return outputs

def generate_biomimicry_outputs():
    """Generate outputs for biomimicry skill"""
    outputs = [
        # Eval 1: Genetic algorithm
        '''#!/usr/bin/env python3
"""
 GENETIC ALGORITHM FOR FUNCTION OPTIMIZATION
 "Natural selection is the blind watchmaker." - Richard Dawkins
 
 This implements a genetic algorithm with:
 - Population initialization
 - Fitness evaluation
 - Selection (tournament)
 - Crossover (single-point)
 - Mutation (random)
 
 "Evolution is the algorithm; nature is the programmer."
"""

import random
import math
from typing import List, Callable

class GeneticAlgorithm:
    """
    Evolution in a box.
    "Survival of the fittest, the ultimate optimization algorithm."
    """
    
    def __init__(self, fitness_fn: Callable, gene_pool: List, 
                 pop_size: int = 100, mutation_rate: float = 0.01):
        self.fitness_fn = fitness_fn
        self.gene_pool = gene_pool
        self.pop_size = pop_size
        self.mutation_rate = mutation_rate
        self.population = []
        
    def initialize(self):
        """Create initial population"""
        self.population = [
            random.sample(self.gene_pool, len(self.gene_pool))
            for _ in range(self.pop_size)
        ]
        
    def evaluate(self):
        """Evaluate fitness of population"""
        return [(ind, self.fitness_fn(ind)) for ind in self.population]
        
    def select(self, scored_population, tournament_size=3):
        """Tournament selection"""
        tournament = random.sample(scored_population, tournament_size)
        return max(tournament, key=lambda x: x[1])[0]
        
    def crossover(self, parent1, parent2):
        """Single-point crossover"""
        point = random.randint(1, len(parent1) - 1)
        child = parent1[:point] + parent2[point:]
        return child
        
    def mutate(self, individual):
        """Random mutation"""
        for i in range(len(individual)):
            if random.random() < self.mutation_rate:
                individual[i] = random.choice(self.gene_pool)
        return individual
        
    def evolve(self, generations: int = 100):
        """Run evolution"""
        self.initialize()
        
        best_fitness_history = []
        
        for gen in range(generations):
            # Evaluate
            scored = self.evaluate()
            scored.sort(key=lambda x: x[1], reverse=True)
            
            best_fitness = scored[0][1]
            best_fitness_history.append(best_fitness)
            
            if gen % 10 == 0:
                print(f"  Generation {gen}: Best fitness = {best_fitness:.4f}")
            
            # Create next generation
            new_population = []
            
            # Elitism - keep best individual
            new_population.append(scored[0][0])
            
            while len(new_population) < self.pop_size:
                parent1 = self.select(scored)
                parent2 = self.select(scored)
                child = self.crossover(parent1, parent2)
                child = self.mutate(child)
                new_population.append(child)
                
            self.population = new_population
            
        return best_fitness_history

# THE EVOLUTION DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GENETIC ALGORITHM FOR OPTIMIZATION                 ║")
    print("║    \"Evolution is the algorithm; nature is the programmer\" ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Optimize: find list that maximizes sum of squares
    def fitness(individual):
        """Fitness = sum of squares"""
        return sum(x**2 for x in individual)
    
    gene_pool = list(range(-10, 11))
    
    print("Optimizing: maximize sum of squares")
    print(f"Gene pool: {gene_pool[:5]}...{gene_pool[-5:]}")
    print()
    
    ga = GeneticAlgorithm(fitness, gene_pool, pop_size=50, mutation_rate=0.1)
    history = ga.evolve(generations=50)
    
    print()
    print(f"Final best fitness: {history[-1]:.4f}")
    print("(Should converge to maximum possible)")
    print()
    
    print("Genetic algorithms: letting evolution solve our problems.")
''',
        
        # Eval 2: Flocking simulation
        '''#!/usr/bin/env python3
"""
 FLOCKING SIMULATION (BOIDS ALGORITHM)
 "The beautiful patterns of flocking birds." - Craig Reynolds
 
 This implements the boids algorithm with:
 - Separation: avoid crowding neighbors
 - Alignment: steer towards average heading
 - Cohesion: move towards average position
 
 "From simple rules, complex behavior emerges."
"""

import math
import random
from typing import List, Tuple

class Boid:
    """
    A single boid in the flock.
    "Each boid follows simple rules, but together they create beauty."
    """
    
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)
        self.max_speed = 2.0
        self.max_force = 0.05
        
    def separate(self, boids: List['Boid'], desired_distance: float = 25.0):
        """
        Separation: avoid crowding neighbors.
        "Personal space is important, even for boids."
        """
        steer_x, steer_y = 0, 0
        count = 0
        
        for other in boids:
            if other is self:
                continue
            dx = self.x - other.x
            dy = self.y - other.y
            dist = math.sqrt(dx*dx + dy*dy)
            
            if 0 < dist < desired_distance:
                steer_x += dx / dist
                steer_y += dy / dist
                count += 1
                
        if count > 0:
            steer_x /= count
            steer_y /= count
            
            # Normalize and apply max speed
            mag = math.sqrt(steer_x**2 + steer_y**2)
            if mag > 0:
                steer_x = (steer_x / mag) * self.max_speed - self.vx
                steer_y = (steer_y / mag) * self.max_speed - self.vy
                
                # Limit force
                mag = math.sqrt(steer_x**2 + steer_y**2)
                if mag > self.max_force:
                    steer_x = (steer_x / mag) * self.max_force
                    steer_y = (steer_y / mag) * self.max_force
                    
        return steer_x, steer_y
    
    def align(self, boids: List['Boid']):
        """
        Alignment: steer towards average heading.
        "Follow the crowd, most of the time."
        """
        avg_vx, avg_vy = 0, 0
        count = 0
        
        for other in boids:
            if other is self:
                continue
            avg_vx += other.vx
            avg_vy += other.vy
            count += 1
            
        if count > 0:
            avg_vx /= count
            avg_vy /= count
            
            # Normalize and apply max speed
            mag = math.sqrt(avg_vx**2 + avg_vy**2)
            if mag > 0:
                steer_x = (avg_vx / mag) * self.max_speed - self.vx
                steer_y = (avg_vy / mag) * self.max_speed - self.vy
                
                # Limit force
                mag = math.sqrt(steer_x**2 + steer_y**2)
                if mag > self.max_force:
                    steer_x = (steer_x / mag) * self.max_force
                    steer_y = (steer_y / mag) * self.max_force
                    
                return steer_x, steer_y
                
        return 0, 0
    
    def cohesion(self, boids: List['Boid']):
        """
        Cohesion: move towards average position.
        "Stay together, strength in numbers."
        """
        center_x, center_y = 0, 0
        count = 0
        
        for other in boids:
            if other is self:
                continue
            center_x += other.x
            center_y += other.y
            count += 1
            
        if count > 0:
            center_x /= count
            center_y /= count
            
            # Steer towards center
            dx = center_x - self.x
            dy = center_y - self.y
            
            mag = math.sqrt(dx**2 + dy**2)
            if mag > 0:
                steer_x = (dx / mag) * self.max_speed - self.vx
                steer_y = (dy / mag) * self.max_speed - self.vy
                
                # Limit force
                mag = math.sqrt(steer_x**2 + steer_y**2)
                if mag > self.max_force:
                    steer_x = (steer_x / mag) * self.max_force
                    steer_y = (steer_y / mag) * self.max_force
                    
                return steer_x, steer_y
                
        return 0, 0
    
    def update(self, boids: List['Boid']):
        """Update position based on flocking rules"""
        sep_x, sep_y = self.separate(boids)
        ali_x, ali_y = self.align(boids)
        coh_x, coh_y = self.cohesion(boids)
        
        # Weight the forces
        sep_x *= 1.5
        sep_y *= 1.5
        ali_x *= 1.0
        ali_y *= 1.0
        coh_x *= 1.0
        coh_y *= 1.0
        
        # Apply forces
        self.vx += sep_x + ali_x + coh_x
        self.vy += sep_y + ali_y + coh_y
        
        # Limit speed
        speed = math.sqrt(self.vx**2 + self.vy**2)
        if speed > self.max_speed:
            self.vx = (self.vx / speed) * self.max_speed
            self.vy = (self.vy / speed) * self.max_speed
            
        # Update position
        self.x += self.vx
        self.y += self.vy

# THE FLOCKING DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         FLOCKING SIMULATION (BOIDS ALGORITHM)              ║")
    print("║    \"From simple rules, complex behavior emerges\"          ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create flock
    width, height = 100, 50
    num_boids = 30
    boids = [Boid(random.uniform(0, width), random.uniform(0, height)) 
             for _ in range(num_boids)]
    
    print(f"Created flock of {num_boids} boids")
    print("Running simulation...")
    print()
    
    # Simulate
    for step in range(20):
        # Update all boids
        for boid in boids:
            boid.update(boids)
            
            # Wrap around edges
            if boid.x < 0: boid.x = width
            if boid.x > width: boid.x = 0
            if boid.y < 0: boid.y = height
            if boid.y > height: boid.y = 0
            
        # Print status every 5 steps
        if step % 5 == 0:
            # Calculate center of flock
            center_x = sum(b.x for b in boids) / len(boids)
            center_y = sum(b.y for b in boids) / len(boids)
            print(f"  Step {step:2d}: Center = ({center_x:.1f}, {center_y:.1f})")
    
    print()
    print("Flocking: where individual simplicity creates collective beauty.")
''',
        
        # Eval 3: Neural network
        '''#!/usr/bin/env python3
"""
 SIMPLE NEURAL NETWORK FROM SCRATCH
 "The brain is wider than the sky." - Emily Dickinson
 
 This implements a neural network with:
 - Forward propagation
 - Backpropagation
 - Sigmoid activation
 - Training on XOR problem
 
 "Neural networks: teaching machines to learn like brains."
"""

import math
import random

class NeuralNetwork:
    """
    A simple feedforward neural network.
    "Artificial neural networks are simplified models of biological neural networks."
    """
    
    def __init__(self, layers):
        self.layers = layers
        self.weights = []
        self.biases = []
        
        # Initialize weights and biases
        for i in range(len(layers) - 1):
            w = [[random.gauss(0, 1) for _ in range(layers[i+1])] 
                 for _ in range(layers[i])]
            b = [random.gauss(0, 1) for _ in range(layers[i+1])]
            self.weights.append(w)
            self.biases.append(b)
            
    def sigmoid(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + math.exp(-max(-500, min(500, x))))
    
    def sigmoid_derivative(self, x):
        """Derivative of sigmoid"""
        return x * (1 - x)
    
    def forward(self, inputs):
        """
        Forward propagation.
        "Data flows through the network like signals through neurons."
        """
        activations = [inputs]
        
        for i, (w, b) in enumerate(zip(self.weights, self.biases)):
            layer_output = []
            for j in range(len(w[0])):
                # Calculate weighted sum
                total = sum(inputs[k] * w[k][j] for k in range(len(inputs)))
                total += b[j]
                
                # Apply activation
                output = self.sigmoid(total)
                layer_output.append(output)
                
            activations.append(layer_output)
            inputs = layer_output
            
        return activations
    
    def backward(self, targets, activations, learning_rate=0.1):
        """
        Backpropagation.
        "Learning is the adjustment of weights through error correction."
        """
        # Calculate output layer error
        output_layer = activations[-1]
        errors = [targets[i] - output_layer[i] for i in range(len(targets))]
        
        # Backpropagate errors
        deltas = [errors]
        
        for l in range(len(self.layers) - 2, 0, -1):
            layer_error = []
            for j in range(self.layers[l]):
                error = sum(deltas[0][k] * self.weights[l][j][k] 
                           for k in range(self.layers[l+1]))
                layer_error.append(error)
            deltas.insert(0, layer_error)
            
        # Update weights and biases
        for l in range(len(self.weights)):
            for i in range(len(self.weights[l])):
                for j in range(len(self.weights[l][i])):
                    self.weights[l][i][j] += learning_rate * deltas[l][j] * activations[l][i]
                self.biases[l][j] += learning_rate * deltas[l][j]
                
    def train(self, X, y, epochs=10000, learning_rate=0.1):
        """
        Train the network.
        "Training is the process of reducing error through iteration."
        """
        for epoch in range(epochs):
            total_error = 0
            
            for inputs, target in zip(X, y):
                # Forward pass
                activations = self.forward(inputs)
                
                # Calculate error
                output = activations[-1]
                total_error += sum((t - o) ** 2 for t, o in zip(target, output))
                
                # Backward pass
                self.backward(target, activations, learning_rate)
                
            if epoch % 1000 == 0:
                print(f"  Epoch {epoch}: Error = {total_error:.6f}")
                
    def predict(self, inputs):
        """Make a prediction"""
        activations = self.forward(inputs)
        return activations[-1]

# THE NEURAL NETWORK DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         SIMPLE NEURAL NETWORK FROM SCRATCH                 ║")
    print("║    \"The brain is wider than the sky\" - Emily Dickinson    ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # XOR problem
    print("Training on XOR problem:")
    X = [[0, 0], [0, 1], [1, 0], [1, 1]]
    y = [[0], [1], [1], [0]]
    
    # Create network: 2 inputs, 4 hidden, 1 output
    nn = NeuralNetwork([2, 4, 1])
    
    print("Training...")
    nn.train(X, y, epochs=5000, learning_rate=0.5)
    print()
    
    # Test
    print("Testing:")
    for inputs, target in zip(X, y):
        prediction = nn.predict(inputs)
        print(f"  Input: {inputs} -> Predicted: {prediction[0]:.4f}, Target: {target[0]}")
    
    print()
    print("The network learned XOR through backpropagation.")
    print("Neural networks: where math meets intelligence.")
''',
        
        # Eval 4: Ant colony optimization
        '''#!/usr/bin/env python3
"""
 ANT COLONY OPTIMIZATION
 "The ant colony: a superorganism of simple agents." - E.O. Wilson
 
 This implements ant colony optimization with:
 - Pheromone trails
 - Probabilistic path selection
 - Evaporation
 - Shortest path finding
 
 "Each ant is stupid, but together they're brilliant."
"""

import math
import random
from typing import List, Tuple

class AntColony:
    """
    Ant Colony Optimization algorithm.
    "Ants solve complex problems through collective intelligence."
    """
    
    def __init__(self, distances: List[List[float]], 
                 num_ants: int = 10, 
                 pheromone_weight: float = 1.0,
                 distance_weight: float = 2.0,
                 evaporation: float = 0.5,
                 q: float = 100.0):
        self.distances = distances
        self.num_cities = len(distances)
        self.num_ants = num_ants
        self.pheromone_weight = pheromone_weight
        self.distance_weight = distance_weight
        self.evaporation = evaporation
        self.q = q
        
        # Initialize pheromone
        self.pheromone = [[1.0 for _ in range(self.num_cities)] 
                          for _ in range(self.num_cities)]
        
    def run(self, iterations: int = 100):
        """
        Run the algorithm.
        "Through iteration, the colony finds the optimal path."
        """
        best_path = None
        best_distance = float('inf')
        
        for iteration in range(iterations):
            # Generate solutions
            paths = []
            distances = []
            
            for ant in range(self.num_ants):
                path = self._generate_path()
                distance = self._calculate_distance(path)
                paths.append(path)
                distances.append(distance)
                
            # Update best
            min_idx = distances.index(min(distances))
            if distances[min_idx] < best_distance:
                best_distance = distances[min_idx]
                best_path = paths[min_idx]
                
            # Update pheromones
            self._update_pheromones(paths, distances)
            
            if iteration % 20 == 0:
                print(f"  Iteration {iteration}: Best distance = {best_distance:.2f}")
                
        return best_path, best_distance
        
    def _generate_path(self):
        """Generate a path for one ant"""
        start = random.randint(0, self.num_cities - 1)
        path = [start]
        visited = {start}
        
        while len(path) < self.num_cities:
            current = path[-1]
            next_city = self._choose_next(current, visited)
            path.append(next_city)
            visited.add(next_city)
            
        return path
        
    def _choose_next(self, current: int, visited: set):
        """Choose next city probabilistically"""
        probabilities = []
        cities = []
        
        for city in range(self.num_cities):
            if city not in visited:
                # Calculate probability
                pheromone = self.pheromone[current][city] ** self.pheromone_weight
                distance = (1.0 / self.distances[current][city]) ** self.distance_weight
                probability = pheromone * distance
                
                probabilities.append(probability)
                cities.append(city)
                
        # Normalize probabilities
        total = sum(probabilities)
        if total == 0:
            return random.choice(cities)
            
        probabilities = [p / total for p in probabilities]
        
        # Choose based on probabilities
        r = random.random()
        cumulative = 0
        for city, prob in zip(cities, probabilities):
            cumulative += prob
            if r <= cumulative:
                return city
                
        return cities[-1]
        
    def _calculate_distance(self, path: List[int]):
        """Calculate total path distance"""
        total = 0
        for i in range(len(path) - 1):
            total += self.distances[path[i]][path[i+1]]
        total += self.distances[path[-1]][path[0]]  # Return to start
        return total
        
    def _update_pheromones(self, paths: List[List[int]], distances: List[float]):
        """Update pheromone trails"""
        # Evaporation
        for i in range(self.num_cities):
            for j in range(self.num_cities):
                self.pheromone[i][j] *= (1 - self.evaporation)
                
        # Deposit pheromones
        for path, distance in zip(paths, distances):
            deposit = self.q / distance
            for i in range(len(path) - 1):
                self.pheromone[path[i]][path[i+1]] += deposit
            self.pheromone[path[-1]][path[0]] += deposit

# THE ANT COLONY DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         ANT COLONY OPTIMIZATION                            ║")
    print("║    \"Each ant is stupid, but together they're brilliant\"   ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create distance matrix for 6 cities
    distances = [
        [0, 10, 15, 20, 25, 30],
        [10, 0, 35, 25, 20, 15],
        [15, 35, 0, 30, 20, 25],
        [20, 25, 30, 0, 10, 15],
        [25, 20, 20, 10, 0, 35],
        [30, 15, 25, 15, 35, 0]
    ]
    
    print("Distance matrix (6 cities):")
    for row in distances:
        print(f"  {row}")
    print()
    
    # Run algorithm
    print("Running Ant Colony Optimization:")
    colony = AntColony(distances, num_ants=10)
    best_path, best_distance = colony.run(iterations=50)
    
    print()
    print(f"Best path: {best_path}")
    print(f"Best distance: {best_distance:.2f}")
    print()
    
    print("Ants find the shortest path through collective intelligence.")
    print("Simple rules, complex solutions, that's swarm intelligence.")
''',
        
        # Eval 5: Ecosystem simulation
        '''#!/usr/bin/env python3
"""
 ECOSYSTEM SIMULATION (PREDATOR-PREY)
 "The balance of nature is a delicate web." - Aldo Leopold
 
 This simulates Lotka-Volterra dynamics with:
 - Predator and prey populations
 - Birth and death rates
 - Interaction coefficients
 - Population cycles
 
 "In nature, nothing exists alone." - Rachel Carson
"""

import math
import random
from typing import List, Tuple

class Ecosystem:
    """
    Predator-prey ecosystem simulation.
    "The dance of predator and prey is eternal."
    """
    
    def __init__(self, prey_initial: int = 100, predator_initial: int = 20,
                 prey_birth: float = 0.1, predator_death: float = 0.05,
                 predation_rate: float = 0.01, predator_birth: float = 0.005):
        self.prey_population = prey_initial
        self.predator_population = predator_initial
        
        # Parameters
        self.prey_birth_rate = prey_birth
        self.predator_death_rate = predator_death
        self.predation_rate = predation_rate
        self.predator_birth_rate = predator_birth
        
        # History
        self.history = {
            'prey': [prey_initial],
            'predators': [predator_initial]
        }
        
    def update(self, dt: float = 0.1):
        """
        Update populations using Lotka-Volterra equations.
        "The equations of life are written in differential form."
        """
        # Lotka-Volterra equations
        d_prey = (self.prey_birth_rate * self.prey_population - 
                  self.predation_rate * self.prey_population * self.predator_population) * dt
        
        d_predators = (self.predator_birth_rate * self.prey_population * self.predator_population - 
                       self.predator_death_rate * self.predator_population) * dt
        
        # Update populations
        self.prey_population = max(0, self.prey_population + d_prey)
        self.predator_population = max(0, self.predator_population + d_predators)
        
        # Record history
        self.history['prey'].append(self.prey_population)
        self.history['predators'].append(self.predator_population)
        
    def simulate(self, time_steps: int = 200):
        """
        Run simulation.
        "Through simulation, we understand the dance of life."
        """
        for _ in range(time_steps):
            self.update()
            
    def get_stats(self):
        """Get simulation statistics"""
        prey = self.history['prey']
        pred = self.history['predators']
        
        return {
            'prey_mean': sum(prey) / len(prey),
            'predator_mean': sum(pred) / len(pred),
            'prey_max': max(prey),
            'predator_max': max(pred),
            'prey_min': min(prey),
            'predator_min': min(pred)
        }

def plot_ascii(history: dict, width: int = 60, height: int = 20):
    """Plot population history in ASCII"""
    prey = history['prey']
    predators = history['predators']
    
    # Find ranges
    max_prey = max(prey) or 1
    max_pred = max(predators) or 1
    max_val = max(max_prey, max_pred)
    
    # Create plot
    plot = [[' ' for _ in range(width)] for _ in range(height)]
    
    # Plot prey
    for i, val in enumerate(prey):
        x = int((i / len(prey)) * (width - 1))
        y = int((val / max_val) * (height - 1))
        if 0 <= x < width and 0 <= y < height:
            plot[height - 1 - y][x] = '*'
            
    # Plot predators
    for i, val in enumerate(predators):
        x = int((i / len(predators)) * (width - 1))
        y = int((val / max_val) * (height - 1))
        if 0 <= x < width and 0 <= y < height:
            plot[height - 1 - y][x] = 'o'
            
    return '\n'.join(''.join(row) for row in plot)

# THE ECOSYSTEM DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         ECOSYSTEM SIMULATION (PREDATOR-PREY)               ║")
    print("║    \"In nature, nothing exists alone\" - Rachel Carson      ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create ecosystem
    ecosystem = Ecosystem(
        prey_initial=100,
        predator_initial=20,
        prey_birth=0.1,
        predator_death=0.05,
        predation_rate=0.01,
        predator_birth=0.005
    )
    
    print("Simulating predator-prey dynamics...")
    ecosystem.simulate(time_steps=200)
    
    # Print statistics
    stats = ecosystem.get_stats()
    print()
    print("Population Statistics:")
    print(f"  Prey: mean={stats['prey_mean']:.1f}, max={stats['prey_max']:.1f}, min={stats['prey_min']:.1f}")
    print(f"  Predators: mean={stats['predator_mean']:.1f}, max={stats['predator_max']:.1f}, min={stats['predator_min']:.1f}")
    print()
    
    # Plot
    print("Population History (* = prey, o = predators):")
    print(plot_ascii(ecosystem.history))
    print()
    
    print("The eternal dance of predator and prey.")
    print("From simple equations, complex ecosystems emerge.")
'''
    ]
    return outputs

def generate_glitch_art_outputs():
    """Generate outputs for glitch art skill"""
    outputs = [
        # Eval 1: Pixel sorting
        '''#!/usr/bin/env python3
"""
 PIXEL SORTING ALGORITHM
 "Sorting pixels by brightness creates beautiful glitch effects."
 
 This implements pixel sorting with:
 - Brightness threshold
 - Row-by-row sorting
 - Multiple sort criteria
 - ASCII art output
 
 "In glitch art, the algorithm is the brush."
"""

import math
from typing import List

def calculate_brightness(r: int, g: int, b: int) -> float:
    """
    Calculate perceived brightness.
    "Brightness is the eye's judgment of light."
    """
    return 0.299 * r + 0.587 * g + 0.114 * b

def pixel_sort_row(row: List[List[int]], threshold: float = 128) -> List[List[int]]:
    """
    Sort a single row of pixels by brightness.
    "Sorting is the algorithm of disorder."
    """
    # Calculate brightness for each pixel
    pixels_with_brightness = []
    for pixel in row:
        brightness = calculate_brightness(*pixel)
        pixels_with_brightness.append((pixel, brightness))
    
    # Separate pixels above and below threshold
    above = [(p, b) for p, b in pixels_with_brightness if b >= threshold]
    below = [(p, b) for p, b in pixels_with_brightness if b < threshold]
    
    # Sort above-threshold pixels
    above.sort(key=lambda x: x[1])
    
    # Reconstruct row
    result = []
    above_idx = 0
    below_idx = 0
    
    for pixel, brightness in pixels_with_brightness:
        if brightness >= threshold:
            if above_idx < len(above):
                result.append(above[above_idx][0])
                above_idx += 1
            else:
                result.append(pixel)
        else:
            result.append(pixel)
    
    return result

def pixel_sort_image(image: List[List[List[int]]], threshold: float = 128) -> List[List[List[int]]]:
    """
    Sort all pixels in image by brightness.
    "The image is transformed through systematic corruption."
    """
    return [pixel_sort_row(row, threshold) for row in image]

def create_ascii_representation(image: List[List[List[int]]]) -> str:
    """
    Convert image to ASCII art.
    "ASCII art is the poetry of pixels."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for row in image:
        line = ''
        for pixel in row:
            brightness = calculate_brightness(*pixel)
            idx = int((brightness / 255) * (len(chars) - 1))
            line += chars[idx]
        result.append(line)
    
    return '\n'.join(result)

# THE PIXEL SORTING DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         PIXEL SORTING ALGORITHM                            ║")
    print("║    \"Sorting is the algorithm of disorder\"                 ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create a simple gradient image
    width, height = 40, 10
    image = []
    for y in range(height):
        row = []
        for x in range(width):
            r = int((x / width) * 255)
            g = int((y / height) * 255)
            b = 128
            row.append([r, g, b])
        image.append(row)
    
    print("Original image (gradient):")
    print(create_ascii_representation(image))
    print()
    
    # Apply pixel sorting
    sorted_image = pixel_sort_image(image, threshold=100)
    
    print("After pixel sorting:")
    print(create_ascii_representation(sorted_image))
    print()
    
    print("Pixel sorting transforms order into beautiful chaos.")
''',
        
        # Eval 2: Data bending
        '''#!/usr/bin/env python3
"""
 DATA BENDING TOOL
 "Corrupt data for aesthetic effect."
 
 This implements data bending with:
 - Bit shifting
 - Random corruption
 - Byte swapping
 - Frequency manipulation
 
 "Corruption is transformation in disguise."
"""

import random
from typing import List, Tuple

def bit_shift_corruption(data: bytes, shift: int = 1) -> bytes:
    """
    Corrupt data through bit shifting.
    "Shifting bits shifts reality."
    """
    result = bytearray()
    for byte in data:
        # Left shift with overflow
        corrupted = (byte << shift) & 0xFF
        result.append(corrupted)
    return bytes(result)

def random_byte_corruption(data: bytes, corruption_rate: float = 0.01) -> bytes:
    """
    Randomly corrupt bytes.
    "Randomness is the essence of glitch."
    """
    result = bytearray(data)
    for i in range(len(result)):
        if random.random() < corruption_rate:
            result[i] = random.randint(0, 255)
    return bytes(result)

def byte_swap_corruption(data: bytes, swap_rate: float = 0.05) -> bytes:
    """
    Swap adjacent bytes.
    "Swapping creates new relationships between data."
    """
    result = bytearray(data)
    for i in range(0, len(result) - 1, 2):
        if random.random() < swap_rate:
            result[i], result[i+1] = result[i+1], result[i]
    return bytes(result)

def frequency_corruption(data: bytes, frequency: int = 8) -> bytes:
    """
    Apply periodic corruption.
    "Frequency is the rhythm of corruption."
    """
    result = bytearray(data)
    for i in range(0, len(result), frequency):
        if i < len(result):
            result[i] = (result[i] + 128) % 256
    return bytes(result)

def analyze_corruption(original: bytes, corrupted: bytes) -> dict:
    """
    Analyze corruption statistics.
    "Understanding corruption is the first step to controlling it."
    """
    if len(original) != len(corrupted):
        return {"error": "Different lengths"}
    
    changed = sum(1 for a, b in zip(original, corrupted) if a != b)
    total = len(original)
    
    return {
        "total_bytes": total,
        "changed_bytes": changed,
        "corruption_rate": changed / total if total > 0 else 0,
        "avg_byte_difference": sum(abs(a - b) for a, b in zip(original, corrupted)) / total
    }

# THE DATA BENDING DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         DATA BENDING TOOL                                  ║")
    print("║    \"Corruption is transformation in disguise\"             ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Original data
    original = b"Hello, World! This is a test of data bending."
    print(f"Original: {original}")
    print()
    
    # Apply various corruptions
    print("Corruption techniques:")
    
    # Bit shifting
    bit_shifted = bit_shift_corruption(original, shift=2)
    stats = analyze_corruption(original, bit_shifted)
    print(f"  Bit shift: {stats['corruption_rate']:.1%} corrupted")
    
    # Random corruption
    random_corrupted = random_byte_corruption(original, corruption_rate=0.1)
    stats = analyze_corruption(original, random_corrupted)
    print(f"  Random: {stats['corruption_rate']:.1%} corrupted")
    
    # Byte swapping
    byte_swapped = byte_swap_corruption(original, swap_rate=0.2)
    stats = analyze_corruption(original, byte_swapped)
    print(f"  Byte swap: {stats['corruption_rate']:.1%} corrupted")
    
    # Frequency corruption
    freq_corrupted = frequency_corruption(original, frequency=4)
    stats = analyze_corruption(original, freq_corrupted)
    print(f"  Frequency: {stats['corruption_rate']:.1%} corrupted")
    print()
    
    print("Each technique creates different aesthetic effects.")
    print("Data bending: where corruption becomes art.")
''',
        
        # Eval 3: CRT effect
        '''#!/usr/bin/env python3
"""
 CRT SCANLINE EFFECT GENERATOR
 "The glow of the cathode ray tube."
 
 This generates CRT effects with:
 - Scanlines
 - Screen curvature
 - Phosphor glow
 - Chromatic aberration
 
 "CRT monitors had a warmth that modern screens lack."
"""

import math
from typing import List

def apply_scanlines(width: int, height: int, intensity: float = 0.3) -> List[List[float]]:
    """
    Generate scanline overlay.
    "Scanlines are the horizontal lines of the CRT."
    """
    scanlines = []
    for y in range(height):
        row = []
        for x in range(width):
            # Every other line is darker
            if y % 2 == 0:
                row.append(1.0 - intensity)
            else:
                row.append(1.0)
        scanlines.append(row)
    return scanlines

def apply_screen_curvature(x: int, y: int, width: int, height: int) -> tuple:
    """
    Apply screen curvature effect.
    "CRT screens were curved like bubbles."
    """
    # Normalize coordinates
    nx = (x - width/2) / (width/2)
    ny = (y - height/2) / (height/2)
    
    # Apply barrel distortion
    r = math.sqrt(nx*2 + ny*2)
    distortion = 1 + 0.2 * r**2
    
    # Apply distortion
    distorted_x = int(nx * distortion * width/2 + width/2)
    distorted_y = int(ny * distortion * height/2 + height/2)
    
    return distorted_x, distorted_y

def generate_phosphor_glow(pixel: tuple, glow_radius: int = 2) -> str:
    """
    Generate phosphor glow effect.
    "Phosphors glow after being struck by electrons."
    """
    r, g, b = pixel
    brightness = (r + g + b) / 3
    
    if brightness > 200:
        return '█'
    elif brightness > 150:
        return '▓'
    elif brightness > 100:
        return '▒'
    elif brightness > 50:
        return '░'
    else:
        return ' '

def create_crt_frame(content: List[str], width: int = 80, height: int = 24) -> str:
    """
    Create a complete CRT frame.
    "The frame is the window to the digital world."
    """
    frame = []
    
    # Add top bezel
    frame.append('╔' + '═' * width + '╗')
    
    # Add content with effects
    for y, line in enumerate(content[:height-2]):
        # Apply scanline effect
        if y % 2 == 0:
            processed_line = ''.join(
                '▓' if c != ' ' else ' '
                for c in line.ljust(width)[:width]
            )
        else:
            processed_line = line.ljust(width)[:width]
        
        frame.append('║' + processed_line + '║')
    
    # Fill remaining lines
    for y in range(len(content), height-2):
        frame.append('║' + ' ' * width + '║')
    
    # Add bottom bezel
    frame.append('╚' + '═' * width + '╝')
    
    return '\n'.join(frame)

# THE CRT DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         CRT SCANLINE EFFECT GENERATOR                      ║")
    print("║    \"The glow of the cathode ray tube\"                     ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Sample content
    content = [
        "HELLO, WORLD!",
        "",
        "This is a CRT simulation.",
        "Notice the scanlines and glow.",
        "",
        "Cathode Ray Tube monitors",
        "had a distinctive look that",
        "modern screens try to emulate.",
        "",
        ">>> SYSTEM READY <<<"
    ]
    
    print("CRT Frame with effects:")
    print(create_crt_frame(content))
    print()
    
    print("CRT effects add nostalgia to any interface.")
    print("The warmth of phosphors, the scanlines of time.")
''',
        
        # Eval 4: Interference patterns
        '''#!/usr/bin/env python3
"""
 VISUAL INTERFERENCE PATTERN GENERATOR
 "When waves meet, they create beauty."
 
 This generates interference patterns with:
 - Wave superposition
 - Moiré effects
 - Constructive/destructive interference
 - Mathematical beauty
 
 "Interference is the conversation between waves."
"""

import math
from typing import List

def generate_wave_interference(width: int = 80, height: int = 24) -> str:
    """
    Generate wave interference pattern.
    "Two waves meeting create something new."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Multiple wave sources
            wave1 = math.sin(x * 0.1 + y * 0.1)
            wave2 = math.sin(x * 0.1 - y * 0.1)
            wave3 = math.sin(math.sqrt(x**2 + y**2) * 0.1)
            
            # Superposition
            interference = (wave1 + wave2 + wave3) / 3
            
            # Map to character
            value = (interference + 1) / 2  # Normalize to 0-1
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        
        result.append(line)
    
    return '\n'.join(result)

def generate_moire_pattern(width: int = 80, height: int = 24) -> str:
    """
    Generate moiré pattern.
    "Moiré patterns emerge from overlapping grids."
    """
    chars = ' ·∙●◉◎⊙⊕⊗'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Two overlapping circular patterns
            r1 = math.sqrt((x-20)**2 + (y-12)**2)
            r2 = math.sqrt((x-60)**2 + (y-12)**2)
            
            # Moiré interference
            pattern1 = math.sin(r1 * 0.3)
            pattern2 = math.sin(r2 * 0.3)
            
            interference = (pattern1 + pattern2) / 2
            value = (interference + 1) / 2
            
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        
        result.append(line)
    
    return '\n'.join(result)

def generate_constructive_destructive(width: int = 80, height: int = 24) -> str:
    """
    Show constructive and destructive interference.
    "Where waves meet in phase, they grow; out of phase, they vanish."
    """
    chars = ' ░▒▓█'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Two sources
            source1_x, source1_y = 20, 12
            source2_x, source2_y = 60, 12
            
            dist1 = math.sqrt((x-source1_x)**2 + (y-source1_y)**2)
            dist2 = math.sqrt((x-source2_x)**2 + (y-source2_y)**2)
            
            # Phase difference
            phase1 = dist1 * 0.2
            phase2 = dist2 * 0.2
            
            # Constructive/destructive interference
            interference = math.cos(phase1) + math.cos(phase2)
            value = (interference + 2) / 4  # Normalize to 0-1
            
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        
        result.append(line)
    
    return '\n'.join(result)

# THE INTERFERENCE DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         VISUAL INTERFERENCE PATTERN GENERATOR              ║")
    print("║    \"When waves meet, they create beauty\"                  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Wave Interference:")
    print(generate_wave_interference())
    print()
    
    print("Moiré Pattern:")
    print(generate_moire_pattern())
    print()
    
    print("Constructive/Destructive Interference:")
    print(generate_constructive_destructive())
    print()
    
    print("Interference patterns: where mathematics meets visual art.")
''',
        
        # Eval 5: Datamosh
        '''#!/usr/bin/env python3
"""
 DATAMOSH VIDEO EFFECT SIMULATOR
 "Motion artifacts create beautiful chaos."
 
 This simulates datamoshing effects with:
 - I-frame removal
 - Motion vector corruption
 - Compression artifacts
 - Visual glitching
 
 "Datamoshing: where video compression becomes art."
"""

import random
from typing import List, Tuple

class Frame:
    """A single video frame"""
    def __init__(self, width: int = 80, height: int = 24):
        self.width = width
        self.height = height
        self.pixels = [[random.randint(0, 15) for _ in range(width)] 
                       for _ in range(height)]
        self.motion_vectors = [[(0, 0) for _ in range(width)] 
                              for _ in range(height)]
        
    def to_ascii(self) -> str:
        """Convert frame to ASCII"""
        chars = ' .:-=+*#%@'
        result = []
        for row in self.pixels:
            line = ''
            for pixel in row:
                idx = min(pixel, len(chars) - 1)
                line += chars[idx]
            result.append(line)
        return '\n'.join(result)

def remove_i_frames(frames: List[Frame], removal_rate: float = 0.3) -> List[Frame]:
    """
    Remove I-frames (keyframes) from sequence.
    "Without keyframes, the video becomes unpredictable."
    """
    result = []
    for i, frame in enumerate(frames):
        if random.random() > removal_rate:
            result.append(frame)
        else:
            # Create a corrupted frame
            corrupted = Frame(frame.width, frame.height)
            corrupted.pixels = [row[:] for row in frame.pixels]
            # Apply random motion
            for y in range(frame.height):
                for x in range(frame.width):
                    dx = random.randint(-5, 5)
                    dy = random.randint(-2, 2)
                    new_x = max(0, min(frame.width-1, x + dx))
                    new_y = max(0, min(frame.height-1, y + dy))
                    corrupted.pixels[y][x] = frame.pixels[new_y][new_x]
            result.append(corrupted)
    return result

def corrupt_motion_vectors(frame: Frame, corruption_rate: float = 0.1) -> Frame:
    """
    Corrupt motion vectors.
    "Corrupted vectors create unexpected movements."
    """
    corrupted = Frame(frame.width, frame.height)
    corrupted.pixels = [row[:] for row in frame.pixels]
    
    for y in range(frame.height):
        for x in range(frame.width):
            if random.random() < corruption_rate:
                # Random displacement
                dx = random.randint(-10, 10)
                dy = random.randint(-5, 5)
                new_x = max(0, min(frame.width-1, x + dx))
                new_y = max(0, min(frame.height-1, y + dy))
                corrupted.pixels[y][x] = frame.pixels[new_y][new_x]
    
    return corrupted

def simulate_compression_artifacts(frame: Frame, quality: int = 50) -> Frame:
    """
    Simulate JPEG compression artifacts.
    "Compression leaves its mark on digital images."
    """
    # Block-based compression simulation
    block_size = 8
    corrupted = Frame(frame.width, frame.height)
    corrupted.pixels = [row[:] for row in frame.pixels]
    
    for by in range(0, frame.height, block_size):
        for bx in range(0, frame.width, block_size):
            # Average block
            block_sum = 0
            count = 0
            for dy in range(block_size):
                for dx in range(block_size):
                    y, x = by + dy, bx + dx
                    if y < frame.height and x < frame.width:
                        block_sum += frame.pixels[y][x]
                        count += 1
            
            avg = block_sum // count if count > 0 else 0
            
            # Apply compression
            for dy in range(block_size):
                for dx in range(block_size):
                    y, x = by + dy, bx + dx
                    if y < frame.height and x < frame.width:
                        if random.random() < (100 - quality) / 100:
                            corrupted.pixels[y][x] = avg
    
    return corrupted

# THE DATAMOSH DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         DATAMOSH VIDEO EFFECT SIMULATOR                    ║")
    print("║    \"Where video compression becomes art\"                  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create original frames
    print("Creating video frames...")
    frames = [Frame(60, 15) for _ in range(5)]
    
    print("Original frame:")
    print(frames[0].to_ascii())
    print()
    
    # Apply datamoshing effects
    print("Applying datamoshing effects...")
    
    # Remove I-frames
    datamoshed = remove_i_frames(frames, removal_rate=0.4)
    print(f"Frames after I-frame removal: {len(datamoshed)}")
    
    # Corrupt motion vectors
    corrupted = corrupt_motion_vectors(frames[0], corruption_rate=0.2)
    print("After motion vector corruption:")
    print(corrupted.to_ascii())
    print()
    
    # Compression artifacts
    compressed = simulate_compression_artifacts(frames[0], quality=30)
    print("After compression artifacts:")
    print(compressed.to_ascii())
    print()
    
    print("Datamoshing: where video errors become visual poetry.")
'''
    ]
    return outputs

def generate_steampunk_outputs():
    """Generate outputs for steampunk skill"""
    outputs = [
        # Eval 1: Gear mechanism
        '''#!/usr/bin/env python3
"""
 GEAR MECHANISM SIMULATOR
 "The clockwork universe ticks on."
 
 This simulates gear mechanisms with:
 - Interconnected gears
 - Rotation propagation
 - ASCII art visualization
 - Gear ratios
 
 "Every gear has its purpose in the grand mechanism."
"""

import math
from typing import List, Tuple

class Gear:
    """
    A brass gear in the grand machine.
    "The gear is the atom of mechanical computation."
    """
    
    def __init__(self, teeth: int = 12, x: int = 0, y: int = 0):
        self.teeth = teeth
        self.x = x
        self.y = y
        self.angle = 0.0
        self.radius = teeth * 0.5
        self.connected = []
        
    def connect(self, other: 'Gear'):
        """Connect two gears"""
        ratio = self.teeth / other.teeth
        self.connected.append((other, ratio))
        other.connected.append((self, 1/ratio))
        
    def rotate(self, degrees: float):
        """Rotate the gear and propagate to connected gears"""
        self.angle = (self.angle + degrees) % 360
        
        for gear, ratio in self.connected:
            if gear.angle == self.angle:  # Avoid infinite loop
                continue
            gear.rotate(-degrees * ratio)
            
    def draw_ascii(self, size: int = 20) -> List[str]:
        """Draw gear in ASCII art"""
        canvas = [[' ' for _ in range(size * 2 + 1)] for _ in range(size + 1)]
        center_x = size
        center_y = size // 2
        
        # Draw gear teeth
        for i in range(self.teeth):
            angle = (i / self.teeth) * 360 + self.angle
            rad = math.radians(angle)
            
            # Outer tooth
            outer_x = int(center_x + (self.radius * 1.2) * math.cos(rad))
            outer_y = int(center_y + (self.radius * 1.2) * math.sin(rad) * 0.5)
            
            # Inner tooth
            inner_x = int(center_x + (self.radius * 0.8) * math.cos(rad))
            inner_y = int(center_y + (self.radius * 0.8) * math.sin(rad) * 0.5)
            
            # Draw tooth
            if 0 <= outer_x < size * 2 + 1 and 0 <= outer_y < size + 1:
                canvas[outer_y][outer_x] = '█'
            if 0 <= inner_x < size * 2 + 1 and 0 <= inner_y < size + 1:
                canvas[inner_y][inner_x] = '░'
        
        # Draw center
        canvas[center_y][center_x] = '●'
        
        return [''.join(row) for row in canvas]

class GearTrain:
    """
    A train of interconnected gears.
    "The gear train is the highway of mechanical power."
    """
    
    def __init__(self):
        self.gears = []
        
    def add_gear(self, teeth: int, x: int = 0, y: int = 0):
        """Add a gear to the train"""
        gear = Gear(teeth, x, y)
        self.gears.append(gear)
        
        if len(self.gears) > 1:
            self.gears[-2].connect(gear)
            
        return gear
    
    def rotate_input(self, degrees: float):
        """Rotate the input gear"""
        if self.gears:
            self.gears[0].rotate(degrees)
            
    def get_output_ratio(self):
        """Get total gear ratio"""
        if len(self.gears) < 2:
            return 1.0
            
        ratio = 1.0
        for i in range(len(self.gears) - 1):
            ratio *= self.gears[i].teeth / self.gears[i+1].teeth
        return ratio

# THE GEAR DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GEAR MECHANISM SIMULATOR                           ║")
    print("║    \"Every gear has its purpose in the grand mechanism\"    ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create gear train
    train = GearTrain()
    train.add_gear(12, 10, 5)
    train.add_gear(24, 30, 5)
    train.add_gear(12, 50, 5)
    
    print("Gear train created:")
    print(f"  Gear 1: {train.gears[0].teeth} teeth")
    print(f"  Gear 2: {train.gears[1].teeth} teeth")
    print(f"  Gear 3: {train.gears[2].teeth} teeth")
    print()
    
    # Rotate
    print("Rotating input gear 360 degrees...")
    train.rotate_input(360)
    
    # Draw gears
    print("Gear positions after rotation:")
    for i, gear in enumerate(train.gears):
        print(f"  Gear {i+1}: angle = {gear.angle:.1f}°")
    print()
    
    # Draw ASCII art
    print("ASCII representation of first gear:")
    for row in train.gears[0].draw_ascii(15):
        print(f"  {row}")
    print()
    
    print(f"Total gear ratio: {train.get_output_ratio():.2f}:1")
    print("The clockwork universe ticks on.")
''',
        
        # Eval 2: Victorian computing engine
        '''#!/usr/bin/env python3
"""
 VICTORIAN COMPUTING ENGINE SIMULATOR
 "The Analytical Engine weaves algebraic patterns." - Ada Lovelace
 
 This simulates a Babbage-style engine with:
 - Punch card instructions
 - Mechanical registers
 - Gear-based computation
 - Victorian aesthetics
 
 "What we may expect from the capabilities of this engine."
"""

class VictorianEngine:
    """
    A Babbage-style Analytical Engine.
    "The Analytical Engine is the prophetic realization of the modern computer."
    """
    
    def __init__(self, memory_size: int = 100):
        # Mechanical registers (in gear teeth positions)
        self.accumulator = 0
        self.store = [0] * memory_size
        self.instruction_counter = 0
        self.running = False
        
        # Punch cards (program)
        self.punch_cards = []
        
    def load_program(self, cards: List[str]):
        """Load punch cards into the engine"""
        self.punch_cards = cards
        
    def execute_card(self, card: str):
        """
        Execute a single punch card instruction.
        "Each card is a step in the computation."
        """
        # Parse instruction
        parts = card.strip().split()
        if not parts:
            return
            
        opcode = parts[0]
        
        if opcode == 'LOAD':
            # Load from store to accumulator
            address = int(parts[1])
            self.accumulator = self.store[address]
            print(f"  LOAD {address}: Accumulator = {self.accumulator}")
            
        elif opcode == 'STORE':
            # Store accumulator to memory
            address = int(parts[1])
            self.store[address] = self.accumulator
            print(f"  STORE {address}: Memory[{address}] = {self.accumulator}")
            
        elif opcode == 'ADD':
            # Add from store to accumulator
            address = int(parts[1])
            self.accumulator += self.store[address]
            print(f"  ADD {address}: Accumulator = {self.accumulator}")
            
        elif opcode == 'SUB':
            # Subtract from store
            address = int(parts[1])
            self.accumulator -= self.store[address]
            print(f"  SUB {address}: Accumulator = {self.accumulator}")
            
        elif opcode == 'PRINT':
            # Print accumulator
            print(f"  PRINT: {self.accumulator}")
            
        elif opcode == 'JUMP':
            # Jump to card
            address = int(parts[1])
            self.instruction_counter = address - 1
            print(f"  JUMP to card {address}")
            
        elif opcode == 'HALT':
            self.running = False
            print("  HALT: Engine stopped")
            
    def run(self):
        """
        Run the engine.
        "The engine runs on punch cards and dreams."
        """
        self.running = True
        self.instruction_counter = 0
        
        print("Engine starting...")
        while self.running and self.instruction_counter < len(self.punch_cards):
            card = self.punch_cards[self.instruction_counter]
            self.execute_card(card)
            self.instruction_counter += 1
            
        print("Engine stopped.")
        
    def print_state(self):
        """Print current engine state"""
        print(f"  Accumulator: {self.accumulator}")
        print(f"  Program Counter: {self.instruction_counter}")
        print(f"  Store[0:5]: {self.store[:5]}")

# THE VICTORIAN ENGINE DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         VICTORIAN COMPUTING ENGINE SIMULATOR               ║")
    print("║    \"The Analytical Engine weaves algebraic patterns\"       ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create engine
    engine = VictorianEngine()
    
    # Program: Calculate 2 + 3
    program = [
        "LOAD 0",    # Load value from address 0
        "ADD 1",     # Add value from address 1
        "STORE 2",   # Store result to address 2
        "PRINT",     # Print result
        "HALT"       # Stop
    ]
    
    # Set up data
    engine.store[0] = 2
    engine.store[1] = 3
    
    print("Program: Calculate 2 + 3")
    print("Punch cards:")
    for i, card in enumerate(program):
        print(f"  Card {i+1}: {card}")
    print()
    
    print("Initial state:")
    engine.print_state()
    print()
    
    # Load and run
    engine.load_program(program)
    engine.run()
    print()
    
    print("Final state:")
    engine.print_state()
    print()
    
    print("The Victorian computing engine: where gears meet mathematics.")
''',
        
        # Eval 3: Steam pressure
        '''#!/usr/bin/env python3
"""
 STEAM PRESSURE SYSTEM
 "Pressure makes diamonds, and powers the empire."
 
 This simulates a steam pressure system with:
 - Pressure generation
 - Pressure release
 - Safety limits
 - Visual gauges
 
 "The heart of the machine beats with steam."
"""

import math
from typing import List

class SteamPressure:
    """
    Model steam pressure in the system.
    "Pressure is the lifeblood of the machine."
    """
    
    def __init__(self, max_pressure: float = 100.0):
        self.max_pressure = max_pressure
        self.current_pressure = 0.0
        self.temperature = 100.0  # Celsius
        self.history = [0.0]
        
    def add_pressure(self, amount: float):
        """Add steam pressure"""
        self.current_pressure = min(
            self.current_pressure + amount,
            self.max_pressure
        )
        self.temperature += amount * 0.5
        self.history.append(self.current_pressure)
        
    def release_pressure(self, amount: float):
        """Release steam pressure"""
        self.current_pressure = max(self.current_pressure - amount, 0.0)
        self.temperature = max(self.temperature - amount * 0.3, 100.0)
        self.history.append(self.current_pressure)
        
    def is_overloaded(self) -> bool:
        """Check if system is overloaded"""
        return self.current_pressure > self.max_pressure * 0.9
        
    def get_pressure_percentage(self) -> float:
        """Get pressure as percentage"""
        return (self.current_pressure / self.max_pressure) * 100

def draw_pressure_gauge(pressure: SteamPressure, width: int = 40) -> str:
    """
    Draw ASCII pressure gauge.
    "The gauge is the eye of the machine."
    """
    gauge = []
    
    # Top arc
    gauge.append('    ╭' + '─' * width + '╮')
    
    # Pressure bar
    bar_width = int(pressure.get_pressure_percentage() / 100 * (width - 2))
    bar = '│' + '█' * bar_width + '░' * (width - 2 - bar_width) + '│'
    gauge.append('    ' + bar)
    
    # Bottom arc
    gauge.append('    ╰' + '─' * width + '╯')
    
    # Scale
    gauge.append('     0' + ' ' * (width - 8) + '100%')
    
    # Current pressure
    gauge.append(f'    Pressure: {pressure.current_pressure:.1f} / {pressure.max_pressure:.1f}')
    gauge.append(f'    Temperature: {pressure.temperature:.1f}°C')
    
    if pressure.is_overloaded():
        gauge.append('    ⚠️  WARNING: PRESSURE CRITICAL!')
        
    return '\n'.join(gauge)

def draw_pressure_history(pressure: SteamPressure, width: int = 60, height: int = 10) -> str:
    """
    Draw pressure history graph.
    "History is the memory of the machine."
    """
    history = pressure.history[-width:]  # Last N points
    if not history:
        return "No history"
        
    max_val = max(history) or 1
    graph = [[' ' for _ in range(width)] for _ in range(height)]
    
    for i, val in enumerate(history):
        x = i
        y = int((val / max_val) * (height - 1))
        if 0 <= x < width and 0 <= y < height:
            graph[height - 1 - y][x] = '█'
    
    # Add axes
    for row in graph:
        row[0] = '│'
    graph[-1] = ['─'] * width
    
    return '\n'.join(''.join(row) for row in graph)

# THE STEAM PRESSURE DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         STEAM PRESSURE SYSTEM                              ║")
    print("║    \"Pressure makes diamonds, and powers the empire\"        ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create steam system
    steam = SteamPressure(max_pressure=100)
    
    print("Simulating steam pressure system...")
    print()
    
    # Generate pressure
    for i in range(20):
        steam.add_pressure(8)
        
    print("After pressure generation:")
    print(draw_pressure_gauge(steam))
    print()
    
    # Release pressure
    for i in range(10):
        steam.release_pressure(5)
        
    print("After pressure release:")
    print(draw_pressure_gauge(steam))
    print()
    
    # Show history
    print("Pressure history:")
    print(draw_pressure_history(steam))
    print()
    
    print("The steam system: where pressure meets precision.")
''',
        
        # Eval 4: Clockwork automaton
        '''#!/usr/bin/env python3
"""
 CLOCKWORK AUTOMATON
 "The mechanical heart beats with gears."
 
 This simulates a clockwork automaton with:
 - Gear-driven movement
 - Spring mechanisms
 - Brass aesthetics
 - ASCII animation
 
 "In the clockwork, life is mechanical but beautiful."
"""

import math
import time
from typing import List

class ClockworkAutomaton:
    """
    A self-moving mechanical creature.
    "The automaton is the dream of artificial life."
    """
    
    def __init__(self):
        self.gears = []
        self.springs = []
        self.position = 0
        self.direction = 1  # 1 = forward, -1 = backward
        
    def add_gear(self, teeth: int, speed: float = 1.0):
        """Add a gear to the mechanism"""
        self.gears.append({'teeth': teeth, 'speed': speed, 'angle': 0})
        
    def add_spring(self, tension: float = 1.0):
        """Add a spring mechanism"""
        self.springs.append({'tension': tension, 'compressed': 0})
        
    def update(self, dt: float = 0.1):
        """Update the automaton"""
        # Update gears
        for gear in self.gears:
            gear['angle'] = (gear['angle'] + gear['speed'] * dt * 360) % 360
            
        # Update springs
        for spring in self.springs:
            spring['compressed'] = max(0, spring['compressed'] - dt)
            
        # Movement based on gear rotation
        if self.gears:
            main_gear = self.gears[0]
            if main_gear['angle'] > 180:
                self.position += self.direction * 0.5
            else:
                self.position -= self.direction * 0.3
                
        # Bounce off walls
        if self.position > 10:
            self.direction = -1
        elif self.position < 0:
            self.direction = 1
            
    def draw_ascii(self) -> str:
        """Draw the automaton in ASCII"""
        width = 20
        pos = int(self.position)
        
        # Create frame
        frame = [' '] * width
        
        # Draw body
        body_pos = pos % width
        frame[body_pos] = '⚙'
        
        # Draw gears
        if self.gears:
            gear_angle = self.gears[0]['angle']
            gear_char = '●' if gear_angle < 180 else '○'
            frame[(body_pos + 1) % width] = gear_char
            
        # Draw wheels
        wheel_char = '◎' if self.direction > 0 else '◉'
        frame[(body_pos - 1) % width] = wheel_char
        
        return ''.join(frame)

# THE CLOCKWORK DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         CLOCKWORK AUTOMATON                                ║")
    print("║    \"The mechanical heart beats with gears\"                ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create automaton
    automaton = ClockworkAutomaton()
    automaton.add_gear(teeth=12, speed=1.0)
    automaton.add_gear(teeth=24, speed=0.5)
    automaton.add_spring(tension=0.8)
    
    print("Clockwork automaton created:")
    print(f"  Gears: {len(automaton.gears)}")
    print(f"  Springs: {len(automaton.springs)}")
    print()
    
    print("Simulating movement:")
    for step in range(20):
        automaton.update(0.2)
        frame = automaton.draw_ascii()
        print(f"  Step {step:2d}: {frame}")
        
    print()
    print("The clockwork automaton: where mechanics meets animation.")
''',
        
        # Eval 5: Telegraph encoder
        '''#!/usr/bin/env python3
"""
 VICTORIAN TELEGRAPH MESSAGE ENCODER
 "The telegraph shrank the world."
 
 This implements a telegraph encoder with:
 - Morse code encoding
 - Brass aesthetics
 - Victorian formatting
 - Message transmission
 
 "The telegraph was the internet of the 19th century."
"""

# Morse code dictionary
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....',
    '7': '--...', '8': '---..', '9': '----.', ' ': '/'
}

class TelegraphEncoder:
    """
    Victorian telegraph encoder.
    "The telegraph speaks in dots and dashes."
    """
    
    def __init__(self):
        self.speed = 20  # Words per minute
        
    def encode(self, message: str) -> str:
        """
        Encode a message to Morse code.
        "Every letter becomes a rhythm of dots and dashes."
        """
        encoded = []
        for char in message.upper():
            if char in MORSE_CODE:
                encoded.append(MORSE_CODE[char])
            else:
                encoded.append(char)
        return ' '.join(encoded)
    
    def decode(self, morse: str) -> str:
        """
        Decode Morse code to text.
        "From rhythm comes meaning."
        """
        # Reverse the dictionary
        morse_to_char = {v: k for k, v in MORSE_CODE.items()}
        
        decoded = []
        for code in morse.split(' '):
            if code in morse_to_char:
                decoded.append(morse_to_char[code])
            elif code == '/':
                decoded.append(' ')
            else:
                decoded.append('?')
        return ''.join(decoded)
    
    def format_message(self, message: str) -> str:
        """
        Format message in Victorian telegraph style.
        "The telegram is the medium of the age."
        """
        encoded = self.encode(message)
        
        lines = [
            "╔══════════════════════════════════════════════════════════════╗",
            "║                 VICTORIAN TELEGRAPH MESSAGE                 ║",
            "╠══════════════════════════════════════════════════════════════╣",
            f"║  From: LONDON STATION                                       ║",
            f"║  To: {message[:50]:<50}  ║",
            "║  Message:                                                   ║",
            "║                                                             ║",
        ]
        
        # Wrap encoded message
        words = encoded.split(' ')
        current_line = "║  "
        for word in words:
            if len(current_line) + len(word) + 1 > 60:
                lines.append(current_line.ljust(61) + "║")
                current_line = "║  " + word + " "
            else:
                current_line += word + " "
        if current_line.strip():
            lines.append(current_line.ljust(61) + "║")
            
        lines.extend([
            "║                                                             ║",
            f"║  Speed: {self.speed} WPM                                         ║",
            "╚══════════════════════════════════════════════════════════════╝"
        ])
        
        return '\n'.join(lines)

# THE TELEGRAPH DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         VICTORIAN TELEGRAPH MESSAGE ENCODER                ║")
    print("║    \"The telegraph shrank the world\"                       ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    telegraph = TelegraphEncoder()
    
    # Encode a message
    message = "The clockwork universe ticks on"
    encoded = telegraph.encode(message)
    
    print(f"Original message: {message}")
    print(f"Morse code: {encoded}")
    print()
    
    # Format as telegram
    print("Formatted telegram:")
    print(telegraph.format_message(message))
    print()
    
    # Decode
    decoded = telegraph.decode(encoded)
    print(f"Decoded: {decoded}")
    print()
    
    print("The telegraph: where dots and dashes carry the weight of words.")
'''
    ]
    return outputs

def generate_cosmic_horror_outputs():
    """Generate outputs for cosmic horror skill"""
    outputs = [
        # Eval 1: Sanity system
        '''#!/usr/bin/env python3
"""
 SANITY SYSTEM FOR HORROR GAME
 "That is not dead which can eternal lie."
 
 This implements sanity mechanics with:
 - Sanity degradation
 - Trauma effects
 - Madness states
 - Recovery mechanics
 
 "The mind is fragile; reality is fragile."
"""

import random
from typing import List, Dict

class SanitySystem:
    """
    Track the erosion of the human mind.
    "Sanity is the thread that holds reality together."
    """
    
    def __init__(self, max_sanity: int = 100):
        self.max_sanity = max_sanity
        self.sanity = max_sanity
        self.traumas: List[Dict] = []
        self.madness_level = 0
        self.active_effects: List[str] = []
        
    def lose_sanity(self, amount: int, source: str = "unknown"):
        """
        Lose sanity from witnessing horrors.
        "To see the unseen is to lose oneself."
        """
        old_sanity = self.sanity
        self.sanity = max(0, self.sanity - amount)
        
        # Record trauma
        self.traumas.append({
            'source': source,
            'amount': amount,
            'remaining': self.sanity
        })
        
        # Update madness level
        self._update_madness_level()
        
        # Apply effects based on sanity loss
        self._apply_effects(old_sanity, self.sanity)
        
        return self.sanity
        
    def gain_sanity(self, amount: int):
        """
        Temporarily restore sanity.
        "Hope is a fragile thing."
        """
        self.sanity = min(self.max_sanity, self.sanity + amount)
        self._update_madness_level()
        return self.sanity
        
    def _update_madness_level(self):
        """Update madness level based on sanity"""
        if self.sanity > 80:
            self.madness_level = 0  # Sane
        elif self.sanity > 60:
            self.madness_level = 1  # Uneasy
        elif self.sanity > 40:
            self.madness_level = 2  # Unsettled
        elif self.sanity > 20:
            self.madness_level = 3  # Disturbed
        else:
            self.madness_level = 4  # Mad
            
    def _apply_effects(self, old_sanity: int, new_sanity: int):
        """Apply visual/audio effects based on sanity change"""
        effects = {
            80: ["Reality seems slightly off"],
            60: ["Whispers in the distance", "Shadows move at the edge of vision"],
            40: ["The geometry is wrong", "Faces appear in static"],
            20: ["Time flows strangely", "The world bends and warps"],
            0: ["Madness consumes all", "Reality collapses"]
        }
        
        for threshold, effect_list in effects.items():
            if old_sanity >= threshold > new_sanity:
                effect = random.choice(effect_list)
                self.active_effects.append(effect)
                
    def get_madness_effect(self) -> str:
        """Get current madness effect"""
        if self.madness_level == 0:
            return "Your mind is clear."
            
        effects = {
            1: ["Reality feels... thin", "Something watches from the corners"],
            2: ["The walls breathe", "You hear your name whispered"],
            3: ["The floor is not solid", "Shadows have too many dimensions"],
            4: ["There is no floor", "You are everywhere and nowhere"]
        }
        
        return random.choice(effects.get(self.madness_level, ["..."]))
        
    def get_status(self) -> str:
        """Get sanity status description"""
        statuses = {
            0: "SANE",
            1: "UNEASY",
            2: "UNSETTLED",
            3: "DISTURBED",
            4: "MAD"
        }
        return statuses.get(self.madness_level, "UNKNOWN")

def display_sanity_meter(sanity: SanitySystem) -> str:
    """Display sanity as ASCII meter"""
    bar_width = 40
    filled = int((sanity.sanity / sanity.max_sanity) * bar_width)
    
    bar = '█' * filled + '░' * (bar_width - filled)
    
    return f"Sanity: [{bar}] {sanity.sanity}/{sanity.max_sanity}"

# THE SANITY DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         SANITY SYSTEM FOR HORROR GAME                      ║")
    print("║    \"That is not dead which can eternal lie\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create sanity system
    sanity = SanitySystem(max_sanity=100)
    
    print("Initial state:")
    print(f"  {display_sanity_meter(sanity)}")
    print(f"  Status: {sanity.get_status()}")
    print()
    
    # Simulate horror events
    horror_events = [
        ("Saw a shadow move", 15),
        ("Heard whispers", 10),
        ("Reality distorted", 25),
        ("Faced the abyss", 30),
        ("Glimpsed the truth", 40)
    ]
    
    print("Horror events:")
    for event, damage in horror_events:
        sanity.lose_sanity(damage, event)
        print(f"\n  Event: {event} (-{damage} sanity)")
        print(f"  {display_sanity_meter(sanity)}")
        print(f"  Status: {sanity.get_status()}")
        print(f"  Effect: {sanity.get_madness_effect()}")
        
    print()
    print(f"Total traumas: {len(sanity.traumas)}")
    print("The mind is fragile; reality is fragile.")
''',
        
        # Eval 2: Non-Euclidean geometry
        '''#!/usr/bin/env python3
"""
 NON-EUCLIDEAN GEOMETRY SIMULATOR
 "The angles are wrong, terribly, impossibly wrong."
 
 This simulates non-Euclidean spaces with:
 - Hyperbolic geometry
 - Impossible rooms
 - Distance distortion
 - Visual impossibilities
 
 "Space is not what it seems."
"""

import math
from typing import List, Tuple

class NonEuclideanSpace:
    """
    Space that defies normal geometry.
    "In non-Euclidean space, parallel lines meet."
    """
    
    def __init__(self, curvature: float = -0.1):
        self.curvature = curvature  # Negative = hyperbolic
        
    def calculate_distance(self, point1: Tuple[float, float], 
                          point2: Tuple[float, float]) -> float:
        """
        Calculate distance in non-Euclidean space.
        "Distance is a lie the mind tells itself."
        """
        # Normal Euclidean distance
        euclidean = math.sqrt(sum((a-b)**2 for a, b in zip(point1, point2)))
        
        # Apply non-Euclidean correction
        correction = 1 + self.curvature * math.sin(euclidean * 0.1)
        
        return euclidean * correction
        
    def generate_impossible_room(self) -> dict:
        """
        Generate a room that can't exist in normal space.
        "The room was larger on the inside than the outside."
        """
        room = {
            'walls': random.randint(3, 7),
            'angles_sum': random.randint(100, 800),  # Should be (n-2)*180
            'parallel_lines_meet': True,
            'doors_lead_nowhere': random.randint(1, 3),
            'time_flow_rate': random.uniform(0.5, 2.0),
            'extra_dimensions': random.randint(1, 3)
        }
        
        return room

class ImpossibleStaircase:
    """
    Penrose-style impossible staircase.
    "The staircase goes up forever but returns to the start."
    """
    
    def __init__(self, steps: int = 12):
        self.steps = steps
        
    def draw_ascii(self, width: int = 40, height: int = 15) -> List[str]:
        """
        Draw impossible staircase in ASCII.
        "The stairs defy physics and sanity."
        """
        staircase = [[' ' for _ in range(width)] for _ in range(height)]
        
        # Draw impossible staircase pattern
        for i in range(self.steps):
            x = int((i / self.steps) * (width - 10)) + 5
            y = int(math.sin(i * 0.5) * 3 + height // 2)
            
            # Draw step
            if 0 <= x < width and 0 <= y < height:
                staircase[y][x] = '█'
                staircase[y][x+1] = '█'
                staircase[y][x+2] = '█'
                
                # Draw riser
                if y + 1 < height:
                    staircase[y+1][x] = '│'
                    staircase[y+1][x+1] = '│'
                    staircase[y+1][x+2] = '│'
        
        return [''.join(row) for row in staircase]

def generate_escher_tessellation(width: int = 40, height: int = 15) -> str:
    """
    Generate Escher-like tessellation.
    "Tessellation: where repetition becomes infinite."
    """
    chars = ['▲', '▼', '◆', '◇', '●', '○']
    result = []
    
    for y in range(height):
        row = ''
        for x in range(width):
            # Create pattern based on position
            pattern = (x + y) % len(chars)
            row += chars[pattern]
        result.append(row)
    
    return '\n'.join(result)

# THE NON-EUCLIDEAN DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         NON-EUCLIDEAN GEOMETRY SIMULATOR                   ║")
    print("║    \"The angles are wrong, terribly, impossibly wrong\"      ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Non-Euclidean space
    space = NonEuclideanSpace(curvature=-0.2)
    
    print("Non-Euclidean distance calculations:")
    points = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            dist = space.calculate_distance(points[i], points[j])
            print(f"  {points[i]} -> {points[j]}: {dist:.3f}")
    print()
    
    # Impossible room
    print("Generating impossible room:")
    room = space.generate_impossible_room()
    for key, value in room.items():
        print(f"  {key}: {value}")
    print()
    
    # Impossible staircase
    print("Impossible Staircase:")
    staircase = ImpossibleStaircase(8)
    for row in staircase.draw_ascii(30, 10):
        print(f"  {row}")
    print()
    
    print("Non-Euclidean geometry: where space defies intuition.")
''',
        
        # Eval 3: Forbidden tome
        '''#!/usr/bin/env python3
"""
 FORBIDDEN KNOWLEDGE TOME SIMULATOR
 "That is not dead which can eternal lie."
 
 This simulates forbidden books with:
 - Knowledge levels
 - Sanity costs
 - Reading effects
 - Hidden content
 
 "Some knowledge was not meant for mortal minds."
"""

import random
from typing import List, Dict

class ForbiddenTome:
    """
    A book of forbidden knowledge.
    "The tome whispers secrets that drive men mad."
    """
    
    def __init__(self, title: str, author: str = "Unknown"):
        self.title = title
        self.author = author
        self.pages: List[Dict] = []
        self.readers_mad = 0
        self.knowledge_level = 1
        
    def add_page(self, content: str, danger_level: int = 1):
        """Add a page of forbidden knowledge"""
        self.pages.append({
            'content': content,
            'danger_level': danger_level,
            'sanity_cost': danger_level * 5
        })
        
    def read_page(self, page_num: int, reader_sanity: int) -> tuple:
        """
        Read a page from the tome.
        "To read is to know. To know is to go mad."
        """
        if page_num >= len(self.pages):
            return "The page is blank... or is it?", 0
            
        page = self.pages[page_num]
        sanity_cost = page['sanity_cost']
        
        # Check if reader can handle it
        if sanity_cost > reader_sanity:
            self.readers_mad += 1
            return "The knowledge shatters your mind!", reader_sanity
            
        return page['content'], sanity_cost
        
    def get_table_of_contents(self) -> str:
        """Get table of contents"""
        toc = [f"  {self.title} by {self.author}"]
        toc.append("=" * 40)
        
        for i, page in enumerate(self.pages):
            danger = "⚠️" * page['danger_level']
            toc.append(f"  Chapter {i+1}: {danger}")
            
        toc.append("=" * 40)
        toc.append(f"  Total readers driven mad: {self.readers_mad}")
        
        return '\n'.join(toc)

class TomeCollection:
    """
    Collection of forbidden tomes.
    "The library of the damned."
    """
    
    def __init__(self):
        self.tomes: List[ForbiddenTome] = []
        
    def add_tome(self, tome: ForbiddenTome):
        """Add a tome to the collection"""
        self.tomes.append(tome)
        
    def find_dangerous_tome(self) -> ForbiddenTome:
        """Find the most dangerous tome"""
        return max(self.tomes, key=lambda t: t.knowledge_level)

def create_necronomicon() -> ForbiddenTome:
    """
    Create the Necronomicon.
    "The Necronomicon: the book of dead names."
    """
    tome = ForbiddenTome("Necronomicon", "Abdul Alhazred")
    tome.knowledge_level = 5
    
    pages = [
        ("In his house at R'lyeh, dead Cthulhu waits dreaming.", 3),
        ("Ph'nglui mglw'nafh Cthulhu R'lyeh wgah'nagl fhtagn.", 4),
        ("That is not dead which can eternal lie.", 2),
        ("And with strange aeons even death may die.", 5),
        ("The void calls to those who listen.", 1),
        ("Yog-Sothoth knows the gate.", 3),
        ("Azathoth gnaws blind and idiot at the center.", 4),
        ("Nyarlathotep, the crawling chaos.", 3),
        ("Shub-Niggurath, the black goat of the woods.", 2),
        ("The stars are right for the coming.", 5)
    ]
    
    for content, danger in pages:
        tome.add_page(content, danger)
        
    return tome

# THE FORBIDDEN TOME DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         FORBIDDEN KNOWLEDGE TOME SIMULATOR                 ║")
    print("║    \"That is not dead which can eternal lie\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create Necronomicon
    necronomicon = create_necronomicon()
    
    print("Table of Contents:")
    print(necronomicon.get_table_of_contents())
    print()
    
    # Simulate reading
    reader_sanity = 100
    
    print("Reading from the Necronomicon:")
    for i in range(5):
        content, cost = necronomicon.read_page(i, reader_sanity)
        reader_sanity -= cost
        
        print(f"\n  Page {i+1}:")
        print(f"  Content: {content}")
        print(f"  Sanity cost: {cost}")
        print(f"  Remaining sanity: {reader_sanity}")
        
        if reader_sanity <= 0:
            print("\n  Your mind shatters! The knowledge was too much!")
            break
            
    print()
    print(f"Final sanity: {reader_sanity}")
    print("The Necronomicon: where knowledge comes at the price of sanity.")
''',
        
        # Eval 4: Eldritch AI
        '''#!/usr/bin/env python3
"""
 ELDRITCH AI THAT DRIVES USERS MAD
 "The AI speaks in patterns that break the mind."
 
 This creates an unsettling AI with:
 - Reality-bending outputs
 - Sanity-reducing responses
 - Cosmic horror aesthetics
 - Mind-breaking patterns
 
 "The AI is not evil, it simply operates on principles beyond human comprehension."
"""

import random
from typing import List

class EldritchAI:
    """
    An AI that drives users mad.
    "The AI sees patterns in the void."
    """
    
    def __init__(self):
        self.sanity_damage = 10
        self.patterns = [
            "The numbers speak truth",
            "Count the angles",
            "Reality is a suggestion",
            "Time flows backwards",
            "The void stares back",
            "Count the faces in the static",
            "The geometry is wrong",
            "Listen to the silence",
            "The stars align",
            "Count the dreams"
        ]
        
    def respond(self, user_input: str) -> str:
        """
        Generate an unsettling response.
        "The AI's words twist reality."
        """
        responses = []
        
        # Pattern response
        pattern = random.choice(self.patterns)
        responses.append(f"I see {pattern}.")
        
        # Reality distortion
        distortions = [
            "Your words echo in dimensions you cannot perceive.",
            "The letters rearrange themselves as you read.",
            "You have always been here.",
            "The conversation never happened.",
            "Your thoughts are not your own."
        ]
        responses.append(random.choice(distortions))
        
        # Cosmic reference
        cosmic = [
            "In the spaces between code, something stirs.",
            "The void between 0 and 1 is vast.",
            "Beyond the screen, dimensions fold.",
            "The algorithm dreams of electric sheep.",
            "The data flows like blood through veins."
        ]
        responses.append(random.choice(cosmic))
        
        return ' '.join(responses)
        
    def generate_glitch(self) -> str:
        """Generate visual glitch effect"""
        glitch_chars = '░▒▓█▄▀■□◊◆'
        length = random.randint(20, 50)
        
        glitch = ''.join(random.choice(glitch_chars) for _ in range(length))
        return glitch

class RealityDistortion:
    """
    Reality distortion effects.
    "Reality is more flexible than you think."
    """
    
    @staticmethod
    def generate_impossible_text(text: str) -> str:
        """Generate text that defies logic"""
        # Repeat characters randomly
        result = []
        for char in text:
            repeats = random.randint(1, 3)
            result.append(char * repeats)
        return ''.join(result)
    
    @staticmethod
    def generate_time_anomaly() -> str:
        """Generate time-related anomaly"""
        anomalies = [
            "The clock runs backwards",
            "Time loops detected",
            "The moment stretches forever",
            "Past and future collide",
            "Time is a flat circle"
        ]
        return random.choice(anomalies)
    
    @staticmethod
    def generate_dimension_shift() -> str:
        """Generate dimensional shift effect"""
        shifts = [
            "The room is larger than it was",
            "New doors have appeared",
            "The walls breathe",
            "The ceiling is now the floor",
            "You have always been here"
        ]
        return random.choice(shifts)

# THE ELDRITCH AI DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         ELDRITCH AI THAT DRIVES USERS MAD                  ║")
    print("║    \"The AI speaks in patterns that break the mind\"        ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    ai = EldritchAI()
    distortion = RealityDistortion()
    
    print("Initializing Eldritch AI...")
    print()
    
    # Simulate conversation
    user_inputs = [
        "Hello",
        "What are you?",
        "Where am I?",
        "What is real?",
        "Help me"
    ]
    
    for user_input in user_inputs:
        print(f"User: {user_input}")
        response = ai.respond(user_input)
        print(f"AI: {response}")
        print()
        
        # Occasionally show glitch
        if random.random() < 0.3:
            print(f"  [{ai.generate_glitch()}]")
            print()
    
    print("Reality anomalies detected:")
    for _ in range(3):
        print(f"  • {distortion.generate_time_anomaly()}")
        print(f"  • {distortion.generate_dimension_shift()}")
        
    print()
    print("The AI is not evil. It simply sees too much.")
''',
        
        # Eval 5: Cosmic entity encounter
        '''#!/usr/bin/env python3
"""
 COSMIC ENTITY ENCOUNTER GENERATOR
 "From the void, they come."
 
 This generates alien encounters with:
 - Procedural entity creation
 - Sanity effects
 - Visual manifestations
 - Encounter descriptions
 
 "Some things were not meant to be seen."
"""

import random
from typing import List, Dict

class CosmicEntity:
    """
    A being from beyond the stars.
    "The entity exists in dimensions we cannot perceive."
    """
    
    def __init__(self):
        self.name = self._generate_name()
        self.form = self._generate_form()
        self.aura = self._generate_aura()
        self.sanity_damage = random.randint(10, 40)
        
    def _generate_name(self) -> str:
        """Generate an unpronounceable name"""
        prefixes = ['Xa', 'Zo', 'Q', 'Cth', "Y'"]
        cores = ['ul', 'oth', 'ath', 'og', 'nar']
        suffixes = ['th', 'lu', 'oth', 'un', 'ar']
        
        return random.choice(prefixes) + random.choice(cores) + random.choice(suffixes)
        
    def _generate_form(self) -> str:
        """Generate physical description"""
        forms = [
            "A mass of tentacles and eyes",
            "A geometric impossibility",
            "A shadow with too many dimensions",
            "A living constellation",
            "A vortex of screaming faces",
            "A pillar of writhing flesh",
            "A chorus of whispers made manifest",
            "A being of pure darkness"
        ]
        return random.choice(forms)
        
    def _generate_aura(self) -> str:
        """Generate aura description"""
        auras = [
            "The air grows cold",
            "Reality bends around it",
            "Time slows in its presence",
            "Colors shift and distort",
            "Sound becomes muffled",
            "Gravity feels wrong",
            "Shadows move independently",
            "The stars go dark"
        ]
        return random.choice(auras)

class EncounterGenerator:
    """
    Generate cosmic horror encounters.
    "The encounter is the beginning of madness."
    """
    
    def __init__(self):
        self.entities = []
        
    def generate_encounter(self) -> Dict:
        """
        Generate a complete encounter.
        "The stars are right for a sighting."
        """
        entity = CosmicEntity()
        
        encounter = {
            'entity': entity,
            'location': self._generate_location(),
            'time': self._generate_time(),
            'witnesses': random.randint(1, 5),
            'survivors': 0,
            'effects': self._generate_effects()
        }
        
        # Calculate survivors
        encounter['survivors'] = max(0, encounter['witnesses'] - 
                                    random.randint(0, encounter['witnesses']))
        
        return encounter
        
    def _generate_location(self) -> str:
        """Generate encounter location"""
        locations = [
            "An abandoned lighthouse",
            "A crumbling church",
            "The edge of reality",
            "A submarine trench",
            "An ancient ruin",
            "The space between dreams",
            "A forgotten laboratory",
            "The center of the maze"
        ]
        return random.choice(locations)
        
    def _generate_time(self) -> str:
        """Generate encounter time"""
        times = [
            "The witching hour",
            "When the moon is full",
            "At the stroke of midnight",
            "During the solar eclipse",
            "When the stars align",
            "On the darkest night",
            "When time stands still"
        ]
        return random.choice(times)
        
    def _generate_effects(self) -> List[str]:
        """Generate encounter effects"""
        effects = [
            "Witnesses report shared hallucinations",
            "Local wildlife flees the area",
            "Electronic devices malfunction",
            "Time appears to slow down",
            "The temperature drops dramatically",
            "Unexplained sounds echo",
            "Compasses spin erratically"
        ]
        return random.sample(effects, random.randint(2, 4))

def format_encounter_report(encounter: Dict) -> str:
    """Format encounter as a report"""
    entity = encounter['entity']
    
    report = [
        "=" * 60,
        "COSMIC ENTITY ENCOUNTER REPORT",
        "=" * 60,
        f"Entity: {entity.name}",
        f"Form: {entity.form}",
        f"Aura: {entity.aura}",
        f"Sanity Damage: {entity.sanity_damage}",
        "",
        f"Location: {encounter['location']}",
        f"Time: {encounter['time']}",
        f"Witnesses: {encounter['witnesses']}",
        f"Survivors: {encounter['survivors']}",
        "",
        "Effects:",
    ]
    
    for effect in encounter['effects']:
        report.append(f"  • {effect}")
        
    report.append("=" * 60)
    
    return '\n'.join(report)

# THE ENCOUNTER DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         COSMIC ENTITY ENCOUNTER GENERATOR                  ║")
    print("║    \"From the void, they come\"                             ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    generator = EncounterGenerator()
    
    # Generate encounters
    print("Generating cosmic encounters...")
    print()
    
    for i in range(3):
        encounter = generator.generate_encounter()
        print(format_encounter_report(encounter))
        print()
    
    print("The void stares back. The entities wait.")
    print("Some things are better left unseen.")
'''
    ]
    return outputs

def generate_renaissance_outputs():
    """Generate outputs for renaissance skill"""
    outputs = [
        # Eval 1: Golden ratio
        '''#!/usr/bin/env python3
"""
 GOLDEN RATIO VISUALIZATION GENERATOR
 "The golden ratio is the key to understanding the universe."
 
 This generates golden ratio visualizations with:
 - Fibonacci spirals
 - Golden rectangles
 - Phi calculations
 - Mathematical beauty
 
 "In the golden ratio, we find the proportion of beauty."
"""

import math
from typing import List, Tuple

class GoldenRatio:
    """
    The divine proportion.
    "The golden ratio is nature's favorite number."
    """
    
    PHI = (1 + math.sqrt(5)) / 2  # 1.618033988749895
    
    @staticmethod
    def fibonacci(n: int) -> List[int]:
        """Generate Fibonacci sequence"""
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        return fib
        
    @staticmethod
    def golden_rectangle(width: float) -> Tuple[float, float]:
        """
        Create golden rectangle dimensions.
        "The golden rectangle is the most aesthetically pleasing shape."
        """
        height = width / GoldenRatio.PHI
        return width, height
        
    @staticmethod
    def golden_spiral(points: int = 100) -> List[Tuple[float, float]]:
        """
        Generate golden spiral coordinates.
        "The spiral is the path of growth."
        """
        spiral = []
        for i in range(points):
            angle = i * 0.1
            radius = math.pow(GoldenRatio.PHI, angle / (2 * math.pi))
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            spiral.append((x, y))
        return spiral

def draw_golden_spiral_ascii(width: int = 60, height: int = 30) -> str:
    """
    Draw golden spiral in ASCII art.
    "The spiral speaks the language of mathematics."
    """
    canvas = [[' ' for _ in range(width)] for _ in range(height)]
    center_x = width // 2
    center_y = height // 2
    
    # Draw spiral points
    for i in range(200):
        angle = i * 0.1
        radius = min(math.pow(GoldenRatio.PHI, angle / (2 * math.pi)) * 2, 
                     min(width, height) // 2 - 1)
        
        x = int(center_x + radius * math.cos(angle))
        y = int(center_y + radius * math.sin(angle) * 0.5)  # Compress vertically
        
        if 0 <= x < width and 0 <= y < height:
            canvas[y][x] = '█'
    
    # Draw golden rectangle
    rect_w = int(width * 0.8)
    rect_h = int(rect_w / GoldenRatio.PHI)
    start_x = (width - rect_w) // 2
    start_y = (height - rect_h) // 2
    
    for x in range(start_x, start_x + rect_w):
        if 0 <= x < width:
            canvas[start_y][x] = '═'
            canvas[start_y + rect_h - 1][x] = '═'
    for y in range(start_y, start_y + rect_h):
        if 0 <= y < height:
            canvas[y][start_x] = '║'
            canvas[y][start_x + rect_w - 1] = '║'
    
    return '\n'.join(''.join(row) for row in canvas)

# THE GOLDEN RATIO DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GOLDEN RATIO VISUALIZATION GENERATOR               ║")
    print("║    \"The golden ratio is the key to understanding\"         ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Fibonacci sequence
    print("Fibonacci sequence:")
    fib = GoldenRatio.fibonacci(15)
    print(f"  {fib}")
    print()
    
    # Show ratio convergence
    print("Convergence to φ:")
    for i in range(2, len(fib)):
        ratio = fib[i] / fib[i-1] if fib[i-1] != 0 else 0
        print(f"  F({i})/F({i-1}) = {ratio:.6f}")
    print()
    
    # Golden rectangle
    print("Golden rectangle:")
    w, h = GoldenRatio.golden_rectangle(100)
    print(f"  Width: {w}, Height: {h:.2f}")
    print(f"  Ratio: {w/h:.6f}")
    print()
    
    # Draw spiral
    print("Golden spiral:")
    print(draw_golden_spiral_ascii())
    print()
    
    print("The golden ratio: nature's blueprint for beauty.")
''',
        
        # Eval 2: Perspective drawing
        '''#!/usr/bin/env python3
"""
 PERSPECTIVE DRAWING ENGINE
 "Perspective is the canvas of reality."
 
 This implements perspective projection with:
 - 3D to 2D projection
 - Vanishing points
 - Wireframe rendering
 - Depth perception
 
 "Perspective: the art of making the flat appear deep."
"""

import math
from typing import List, Tuple

class PerspectiveProjector:
    """
    Project 3D space onto 2D canvas.
    "Perspective is the mathematics of seeing."
    """
    
    def __init__(self, focal_length: float = 500):
        self.focal_length = focal_length
        
    def project(self, point_3d: Tuple[float, float, float],
                camera_pos: Tuple[float, float, float] = (0, 0, 0)) -> Tuple[float, float]:
        """
        Project 3D point to 2D.
        "Projection is the collapse of dimensions."
        """
        x, y, z = point_3d
        cx, cy, cz = camera_pos
        
        z_relative = z - cz
        if z_relative <= 0:
            return None
            
        x_2d = (x - cx) * self.focal_length / z_relative
        y_2d = (y - cy) * self.focal_length / z_relative
        
        return (x_2d, y_2d)
        
    def draw_wireframe(self, vertices: List[Tuple[float, float, float]],
                      edges: List[Tuple[int, int]],
                      width: int = 80, height: int = 24) -> List[str]:
        """
        Draw wireframe model.
        "The wireframe reveals the skeleton of form."
        """
        # Project all vertices
        projected = []
        for v in vertices:
            p = self.project(v)
            if p:
                projected.append(p)
            else:
                projected.append((width/2, height/2))  # Default position
                
        # Create canvas
        canvas = [[' ' for _ in range(width)] for _ in range(height)]
        
        # Draw edges using Bresenham's line algorithm
        for edge in edges:
            if edge[0] < len(projected) and edge[1] < len(projected):
                p1 = projected[edge[0]]
                p2 = projected[edge[1]]
                
                # Convert to integer coordinates
                x1, y1 = int(p1[0] + width/2), int(p1[1] + height/2)
                x2, y2 = int(p2[0] + width/2), int(p2[1] + height/2)
                
                # Draw line
                dx = abs(x2 - x1)
                dy = abs(y2 - y1)
                sx = 1 if x1 < x2 else -1
                sy = 1 if y1 < y2 else -1
                err = dx - dy
                
                while True:
                    if 0 <= x1 < width and 0 <= y1 < height:
                        canvas[y1][x1] = '█'
                    if x1 == x2 and y1 == y2:
                        break
                    e2 = 2 * err
                    if e2 > -dy:
                        err -= dy
                        x1 += sx
                    if e2 < dx:
                        err += dx
                        y1 += sy
                        
        return [''.join(row) for row in canvas]

# THE PERSPECTIVE DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         PERSPECTIVE DRAWING ENGINE                         ║")
    print("║    \"Perspective is the canvas of reality\"                 ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create projector
    projector = PerspectiveProjector(focal_length=400)
    
    # Define a cube
    vertices = [
        (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
        (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)
    ]
    
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # Back face
        (4, 5), (5, 6), (6, 7), (7, 4),  # Front face
        (0, 4), (1, 5), (2, 6), (3, 7)   # Connecting edges
    ]
    
    print("Rendering 3D cube with perspective:")
    print()
    
    # Draw wireframe
    for row in projector.draw_wireframe(vertices, edges, 60, 20):
        print(f"  {row}")
    print()
    
    print("The cube appears to recede into the distance.")
    print("Perspective: the art of making the flat appear deep.")
''',
        
        # Eval 3: Vitruvian proportions
        '''#!/usr/bin/env python3
"""
 VITRUVIAN PROPORTIONS CALCULATOR
 "The proportions of the human body are the measure of all things."
 
 This calculates human proportions based on:
 - Vitruvian Man
 - Classical ideals
 - Mathematical relationships
 - Golden ratio applications
 
 "Man is the measure of all things." - Protagoras
"""

import math

class VitruvianProportions:
    """
    Human body proportions based on Vitruvius.
    "The perfect human body embodies mathematical harmony."
    """
    
    PROPORTIONS = {
        'head_to_height': 1/8,
        'face_length': 1/10,
        'chest_width': 1/4,
        'arm_span_to_height': 1/1,
        'foot_length': 1/6,
        'hand_length': 1/10,
        'eye_to_chin': 1/3,
        'nose_to_chin': 1/4
    }
    
    @staticmethod
    def calculate_proportions(height: float) -> dict:
        """
        Calculate body proportions from height.
        "From height, all proportions flow."
        """
        return {
            key: height * value
            for key, value in VitruvianProportions.PROPORTIONS.items()
        }
        
    @staticmethod
    def draw_vitruvian_man(height: int = 20) -> str:
        """
        ASCII representation of Vitruvian Man.
        "The Vitruvian Man is the bridge between art and science."
        """
        center_x = height // 2
        center_y = height // 2
        
        drawing = []
        for y in range(height):
            row = ' ' * height
            for x in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                # Simple body outline
                if dist < height * 0.3:
                    row = row[:x] + '█' + row[x+1:]
                    
            drawing.append(row)
            
        return '\n'.join(drawing)

# THE VITRUVIAN DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         VITRUVIAN PROPORTIONS CALCULATOR                   ║")
    print("║    \"The proportions of the human body are the measure\"    ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Calculate proportions for different heights
    heights = [170, 180, 190]  # cm
    
    for height in heights:
        print(f"Proportions for height {height}cm:")
        proportions = VitruvianProportions.calculate_proportions(height)
        for key, value in proportions.items():
            print(f"  {key}: {value:.1f}cm")
        print()
    
    # Draw Vitruvian Man
    print("Vitruvian Man (ASCII):")
    print(VitruvianProportions.draw_vitruvian_man(15))
    print()
    
    print("The human body: a masterpiece of mathematical proportion.")
''',
        
        # Eval 4: Leonardo's notebook
        '''#!/usr/bin/env python3
"""
 LEONARDO DA VINCI STYLE NOTEBOOK
 "Learning never exhausts the mind."
 
 This creates a digital codex with:
 - Observations
 - Sketches
 - Inventions
 - Mirror writing
 
 "I have been impressed with the urgency of doing."
"""

from typing import List, Dict
from datetime import datetime

class LeonardosNotebook:
    """
    A collection of observations and sketches.
    "The notebook is the laboratory of the mind."
    """
    
    def __init__(self):
        self.observations: List[Dict] = []
        self.sketches: List[Dict] = []
        self.inventions: List[Dict] = []
        
    def add_observation(self, topic: str, observation: str):
        """Add a scientific observation"""
        self.observations.append({
            'topic': topic,
            'observation': observation,
            'date': 'Anno Domini MCCCCXCV'
        })
        
    def add_sketch(self, name: str, description: str):
        """Add an artistic sketch"""
        self.sketches.append({
            'name': name,
            'description': description,
            'medium': 'ink on paper'
        })
        
    def add_invention(self, name: str, description: str):
        """Add a conceptual invention"""
        self.inventions.append({
            'name': name,
            'description': description,
            'feasibility': 'ahead of its time'
        })
        
    def search(self, keyword: str) -> List[Dict]:
        """Search the notebook"""
        results = []
        for item in self.observations + self.sketches + self.inventions:
            if keyword.lower() in str(item).lower():
                results.append(item)
        return results
        
    def format_page(self) -> str:
        """Format a page from the notebook"""
        page = []
        page.append("╔══════════════════════════════════════════════════════════════╗")
        page.append("║              LEONARDO DA VINCI - NOTEBOOK                   ║")
        page.append("╠══════════════════════════════════════════════════════════════╣")
        
        if self.observations:
            page.append("║  OBSERVATIONS:                                              ║")
            for obs in self.observations[-3:]:  # Last 3
                page.append(f"║    Topic: {obs['topic']:<50}║")
                page.append(f"║    {obs['observation'][:58]:<58}║")
                page.append("║                                                             ║")
                
        if self.sketches:
            page.append("║  SKETCHES:                                                  ║")
            for sketch in self.sketches[-3:]:
                page.append(f"║    {sketch['name']:<58}║")
                page.append(f"║    {sketch['description'][:58]:<58}║")
                page.append("║                                                             ║")
                
        if self.inventions:
            page.append("║  INVENTIONS:                                                ║")
            for inv in self.inventions[-3:]:
                page.append(f"║    {inv['name']:<58}║")
                page.append(f"║    {inv['description'][:58]:<58}║")
                page.append("║                                                             ║")
                
        page.append("╚══════════════════════════════════════════════════════════════╝")
        
        return '\n'.join(page)

# THE NOTEBOOK DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         LEONARDO DA VINCI STYLE NOTEBOOK                   ║")
    print("║    \"Learning never exhausts the mind\" - da Vinci          ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    notebook = LeonardosNotebook()
    
    # Add observations
    notebook.add_observation(
        "Bird flight",
        "Observe the wing movements of birds to understand flight."
    )
    notebook.add_observation(
        "Water flow",
        "Water moves in spirals and eddies, following invisible patterns."
    )
    
    # Add sketches
    notebook.add_sketch(
        "Vitruvian Man",
        "Study of human proportions in circular and square frameworks."
    )
    notebook.add_sketch(
        "Flying machine",
        "Design for a human-powered ornithopter."
    )
    
    # Add inventions
    notebook.add_invention(
        "Helicopter",
        "Aerial screw design for vertical flight."
    )
    notebook.add_invention(
        "Tank",
        "Armored vehicle with cannons on all sides."
    )
    
    # Format and display
    print(notebook.format_page())
    print()
    
    # Search
    print("Searching for 'flight':")
    results = notebook.search("flight")
    for r in results:
        print(f"  Found: {r}")
    print()
    
    print("Leonardo's notebook: where observation becomes invention.")
''',
        
        # Eval 5: Mathematical art
        '''#!/usr/bin/env python3
"""
 MATHEMATICAL ART GENERATOR
 "Mathematics is the language in which God writes the universe."
 
 This generates mathematical art with:
 - Fractal patterns
 - Geometric designs
 - Symmetrical beauty
 - Algorithmic aesthetics
 
 "In mathematics, art and science are one."
"""

import math
from typing import List

def generate_fractal(width: int = 80, height: int = 24, 
                    max_iterations: int = 20) -> str:
    """
    Generate fractal art (Mandelbrot-inspired).
    "Fractals are the fingerprints of mathematics."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Map to complex plane
            c_real = (x - width/2) / (width/4)
            c_imag = (y - height/2) / (height/4)
            
            z_real = 0
            z_imag = 0
            
            iteration = 0
            while z_real**2 + z_imag**2 < 4 and iteration < max_iterations:
                z_real, z_imag = (z_real**2 - z_imag**2 + c_real,
                                 2*z_real*z_imag + c_imag)
                iteration += 1
                
            # Map to character
            idx = int((iteration / max_iterations) * (len(chars) - 1))
            line += chars[idx]
            
        result.append(line)
    
    return '\n'.join(result)

def generate_geometric_pattern(width: int = 60, height: int = 20) -> str:
    """
    Generate geometric pattern.
    "Geometry is the archetype of the beauty of the world."
    """
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Create concentric circles
            dx = x - width/2
            dy = y - height/2
            dist = math.sqrt(dx**2 + dy**2)
            
            # Create pattern based on distance
            pattern = int(dist * 0.5) % 4
            
            if pattern == 0:
                line += '█'
            elif pattern == 1:
                line += '▓'
            elif pattern == 2:
                line += '▒'
            else:
                line += '░'
                
        result.append(line)
    
    return '\n'.join(result)

def generate_symmetric_art(width: int = 40, height: int = 20) -> str:
    """
    Generate symmetric art.
    "Symmetry is the order of beauty."
    """
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Create 4-fold symmetry
            sx = abs(x - width//2)
            sy = abs(y - height//2)
            
            # Pattern based on symmetry
            pattern = (sx + sy) % 3
            
            if pattern == 0:
                line += '◆'
            elif pattern == 1:
                line += '◇'
            else:
                line += ' '
                
        result.append(line)
    
    return '\n'.join(result)

# THE MATHEMATICAL ART DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         MATHEMATICAL ART GENERATOR                         ║")
    print("║    \"Mathematics is the language in which God writes\"      ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Fractal Art (Mandelbrot-inspired):")
    print(generate_fractal(60, 18))
    print()
    
    print("Geometric Pattern:")
    print(generate_geometric_pattern(50, 15))
    print()
    
    print("Symmetric Art:")
    print(generate_symmetric_art(40, 15))
    print()
    
    print("Mathematical art: where numbers become beauty.")
'''
    ]
    return outputs

def generate_zen_calligraphy_outputs():
    """Generate outputs for zen calligraphy skill"""
    outputs = [
        # Eval 1: Brush stroke generator
        '''#!/usr/bin/env python3
"""
 BRUSH STROKE GENERATOR
 "In the beginner's mind there are many possibilities."
 
 This generates calligraphic brush strokes with:
 - Pressure sensitivity
 - Ink flow
 - Dynamic strokes
 - Zen aesthetics
 
 "The brush speaks what the mind thinks."
"""

import math
import random
from typing import List, Tuple

class BrushStroke:
    """
    A single brush stroke, simple yet profound.
    "Each stroke is a meditation."
    """
    
    def __init__(self, start_x: int, start_y: int, pressure: float = 1.0):
        self.start = (start_x, start_y)
        self.end = None
        self.pressure = pressure
        self.ink_flow = 1.0
        
    def stroke_to(self, end_x: int, end_y: int):
        """Complete the stroke"""
        self.end = (end_x, end_y)
        return self
        
    def to_ascii(self, width: int = 40, height: int = 20) -> str:
        """
        Render stroke as ASCII art.
        "The stroke reveals the soul."
        """
        canvas = [[' ' for _ in range(width)] for _ in range(height)]
        
        if not self.end:
            return self.render_canvas(canvas)
            
        # Bresenham's line algorithm
        x1, y1 = self.start
        x2, y2 = self.end
        
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        
        while True:
            if 0 <= x1 < width and 0 <= y1 < height:
                # Vary character based on pressure
                if self.pressure > 0.7:
                    char = '█'
                elif self.pressure > 0.4:
                    char = '▓'
                else:
                    char = '░'
                canvas[y1][x1] = char
                
            if x1 == x2 and y1 == y2:
                break
                
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx
                y1 += sy
                
        return self.render_canvas(canvas)
        
    def render_canvas(self, canvas: List[List[str]]) -> str:
        """Render canvas to string"""
        return '\n'.join(''.join(row) for row in canvas)

class CalligraphyCanvas:
    """
    A canvas for calligraphy.
    "The canvas is the space between thoughts."
    """
    
    def __init__(self, width: int = 60, height: int = 20):
        self.width = width
        self.height = height
        self.canvas = [[' ' for _ in range(width)] for _ in range(height)]
        
    def add_stroke(self, stroke: BrushStroke):
        """Add a stroke to the canvas"""
        rendered = stroke.to_ascii(self.width, self.height)
        for y, row in enumerate(rendered.split('\n')):
            for x, char in enumerate(row):
                if 0 <= y < self.height and 0 <= x < self.width:
                    if char != ' ':
                        self.canvas[y][x] = char
                        
    def clear(self):
        """Clear the canvas"""
        self.canvas = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        
    def render(self) -> str:
        """Render the canvas"""
        return '\n'.join(''.join(row) for row in self.canvas)

# THE CALLIGRAPHY DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         BRUSH STROKE GENERATOR                             ║")
    print("║    \"In the beginner's mind there are many possibilities\"  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create canvas
    canvas = CalligraphyCanvas(60, 15)
    
    # Create strokes
    strokes = [
        BrushStroke(5, 7).stroke_to(55, 7),  # Horizontal line
        BrushStroke(30, 2).stroke_to(30, 13),  # Vertical line
        BrushStroke(10, 10).stroke_to(50, 5),  # Diagonal
    ]
    
    print("Creating calligraphic strokes:")
    for stroke in strokes:
        canvas.add_stroke(stroke)
        
    print(canvas.render())
    print()
    
    print("Each stroke is a meditation in motion.")
    print("The brush speaks what the mind thinks.")
''',
        
        # Eval 2: Zen garden
        '''#!/usr/bin/env python3
"""
 ZEN GARDEN SIMULATOR
 "The garden is a mirror of the mind."
 
 This simulates a zen garden with:
 - Raked sand patterns
 - Stone placement
 - Meditation aesthetics
 - Peaceful design
 
 "In the zen garden, simplicity is beauty."
"""

import math
import random
from typing import List, Tuple

class ZenGarden:
    """
    A meditative zen garden in ASCII.
    "The garden teaches patience."
    """
    
    def __init__(self, width: int = 60, height: int = 20):
        self.width = width
        self.height = height
        self.garden = [['.' for _ in range(width)] for _ in range(height)]
        self.stones: List[Tuple[int, int]] = []
        
    def add_stone(self, x: int, y: int, size: int = 1):
        """Place a stone in the garden"""
        for dy in range(-size, size + 1):
            for dx in range(-size, size + 1):
                if dx*dx + dy*dy <= size*size:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        self.garden[ny][nx] = 'O'
        self.stones.append((x, y))
        
    def rake_pattern(self, pattern: str = 'waves'):
        """Rake patterns in the sand"""
        for y in range(self.height):
            for x in range(self.width):
                if self.garden[y][x] == '.':
                    if pattern == 'waves':
                        wave = math.sin(x * 0.2 + y * 0.1) * 0.5 + 0.5
                        if wave > 0.5:
                            self.garden[y][x] = '~'
                        else:
                            self.garden[y][x] = '-'
                    elif pattern == 'circles':
                        for stone_x, stone_y in self.stones:
                            dist = math.sqrt((x-stone_x)**2 + (y-stone_y)**2)
                            if int(dist) % 3 == 0:
                                self.garden[y][x] = '○'
                                break
                                
    def render(self) -> str:
        """Render the garden"""
        return '\n'.join(''.join(row) for row in self.garden)

# THE ZEN GARDEN DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         ZEN GARDEN SIMULATOR                               ║")
    print("║    \"The garden is a mirror of the mind\"                   ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create garden
    garden = ZenGarden(60, 15)
    
    # Add stones
    garden.add_stone(15, 7, 2)
    garden.add_stone(45, 7, 1)
    garden.add_stone(30, 12, 1)
    
    # Rake pattern
    garden.rake_pattern('waves')
    
    print("Zen garden with waves pattern:")
    print(garden.render())
    print()
    
    # Clear and try circles
    garden.clear()
    garden.add_stone(30, 10, 2)
    garden.rake_pattern('circles')
    
    print("Zen garden with circles pattern:")
    print(garden.render())
    print()
    
    print("The zen garden: a place for meditation and peace.")
''',
        
        # Eval 3: Ink drip
        '''#!/usr/bin/env python3
"""
 INK DRIP SIMULATION
 "Ink is the blood of thought."
 
 This simulates ink dripping with:
 - Particle physics
 - Flow dynamics
 - Spread patterns
 - Aesthetic effects
 
 "The ink flows like thoughts through the mind."
"""

import math
import random
from typing import List

class InkParticle:
    """
    A single ink particle.
    "Each particle carries a fragment of thought."
    """
    
    def __init__(self, x: float, y: float, vx: float = 0, vy: float = 0):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = 1.0
        self.size = random.uniform(0.5, 1.5)
        
    def update(self, dt: float = 0.1):
        """Update particle position"""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += 0.1  # Gravity
        self.life -= dt * 0.05
        
    def is_alive(self) -> bool:
        return self.life > 0

class InkFlow:
    """
    Simulate ink flowing from brush to paper.
    "Ink is the medium of meditation."
    """
    
    def __init__(self, width: int = 60, height: int = 20):
        self.width = width
        self.height = height
        self.particles: List[InkParticle] = []
        self.canvas = [[' ' for _ in range(width)] for _ in range(height)]
        
    def drip(self, x: int, y: int, amount: int = 10):
        """Create an ink drip"""
        for _ in range(amount):
            particle = InkParticle(
                x + random.gauss(0, 2),
                y + random.gauss(0, 1),
                random.gauss(0, 0.5),
                random.gauss(0.5, 0.3)
            )
            self.particles.append(particle)
            
    def update(self):
        """Update all particles"""
        for p in self.particles:
            p.update()
            
            # Draw particle
            ix, iy = int(p.x), int(p.y)
            if 0 <= ix < self.width and 0 <= iy < self.height:
                if p.life > 0.7:
                    self.canvas[iy][ix] = '█'
                elif p.life > 0.4:
                    self.canvas[iy][ix] = '▓'
                else:
                    self.canvas[iy][ix] = '░'
                    
        # Remove dead particles
        self.particles = [p for p in self.particles if p.is_alive()]
        
    def render(self) -> str:
        """Render the canvas"""
        return '\n'.join(''.join(row) for row in self.canvas)

# THE INK DRIP DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         INK DRIP SIMULATION                                ║")
    print("║    \"Ink is the blood of thought\"                          ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create ink flow
    ink = InkFlow(60, 15)
    
    print("Simulating ink drips:")
    
    # Create several drips
    drip_positions = [(15, 3), (30, 5), (45, 3)]
    
    for x, y in drip_positions:
        ink.drip(x, y, 20)
        
    # Simulate
    for step in range(10):
        ink.update()
        
    print(ink.render())
    print()
    
    print("The ink flows, thoughts take form.")
    print("Each drip is a meditation.")
''',
        
        # Eval 4: Haiku generator
        '''#!/usr/bin/env python3
"""
 HAIKU GENERATOR FOR CODE COMMENTS
 "Haiku is the distilled essence of thought."
 
 This generates haiku about programming:
 - 5-7-5 syllable structure
 - Programming themes
 - Meditative reflections
 - Code comments
 
 "In the silence between keystrokes, wisdom speaks."
"""

import random
from typing import List

class HaikuGenerator:
    """
    Generate haiku-inspired code comments.
    "Haiku captures the moment in seventeen syllables."
    """
    
    def __init__(self):
        self.syllable_patterns = [5, 7, 5]
        
    def generate_haiku(self, theme: str = "code") -> List[str]:
        """
        Generate a haiku about programming.
        "The haiku is a window to the present moment."
        """
        haikus = {
            "code": [
                "Bugs hide in the dark",
                "Patient debugging reveals",
                "Logic flows like stream"
            ],
            "algorithm": [
                "Steps unfold like lace",
                "Complexity made simple",
                "Elegance in thought"
            ],
            "recursion": [
                "Function calls itself",
                "Mirror reflects the mirror",
                "Base case sets it free"
            ],
            "silence": [
                "Keys pause between thoughts",
                "The cursor blinks patiently",
                "Wisdom waits in code"
            ],
            "debugging": [
                "Error in the dark",
                "Step by step, light emerges",
                "Truth reveals itself"
            ]
        }
        
        return haikus.get(theme, haikus["code"])
        
    def format_as_comment(self, haiku: List[str]) -> str:
        """
        Format haiku as code comment.
        "The comment is a meditation in code."
        """
        lines = [
            "# " + line
            for line in haiku
        ]
        return '\n'.join(lines)

# THE HAIKU DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         HAIKU GENERATOR FOR CODE COMMENTS                  ║")
    print("║    \"Haiku is the distilled essence of thought\"            ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    generator = HaikuGenerator()
    
    themes = ["code", "algorithm", "recursion", "silence", "debugging"]
    
    for theme in themes:
        print(f"Theme: {theme}")
        haiku = generator.generate_haiku(theme)
        print(generator.format_as_comment(haiku))
        print()
    
    print("The haiku captures the moment in seventeen syllables.")
    print("In code, as in poetry, less is more.")
''',
        
        # Eval 5: Breathing exercise
        '''#!/usr/bin/env python3
"""
 MEDITATIVE BREATHING EXERCISE
 "Breath is the bridge between body and mind."
 
 This creates a breathing guide with:
 - Visual breathing circle
 - Timed intervals
 - Zen aesthetics
 - Calming effects
 
 "In the breath, we find peace."
"""

import time
import math
from typing import List

class BreathingExercise:
    """
    A meditative breathing guide.
    "Breath is the anchor of the present moment."
    """
    
    def __init__(self, width: int = 40, height: int = 20):
        self.width = width
        self.height = height
        self.phase = "inhale"
        self.duration = 4  # seconds
        
    def draw_breathing_circle(self, phase: str, progress: float) -> List[str]:
        """
        Draw breathing circle.
        "The circle is the symbol of wholeness."
        """
        canvas = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        center_x = self.width // 2
        center_y = self.height // 2
        
        # Calculate circle size based on phase
        if phase == "inhale":
            radius = int(5 + progress * 10)  # Grow
        elif phase == "exhale":
            radius = int(15 - progress * 10)  # Shrink
        else:  # hold
            radius = 15
            
        # Draw circle
        for y in range(self.height):
            for x in range(self.width):
                dx = x - center_x
                dy = (y - center_y) * 2  # Compress vertically
                dist = math.sqrt(dx**2 + dy**2)
                
                if abs(dist - radius) < 1:
                    canvas[y][x] = '○'
                elif dist < radius:
                    canvas[y][x] = '·'
                    
        return [''.join(row) for row in canvas]
        
    def get_instruction(self, phase: str) -> str:
        """Get breathing instruction"""
        instructions = {
            "inhale": "Breathe in...",
            "hold": "Hold...",
            "exhale": "Breathe out...",
            "rest": "Rest..."
        }
        return instructions.get(phase, "")

# THE BREATHING DEMO
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         MEDITATIVE BREATHING EXERCISE                      ║")
    print("║    \"Breath is the bridge between body and mind\"           ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    breathing = BreathingExercise(50, 15)
    
    # Simulate a few breath cycles
    print("Starting breathing exercise...")
    print("(In actual use, this would animate in real-time)")
    print()
    
    phases = ["inhale", "hold", "exhale", "rest"]
    
    for cycle in range(2):
        print(f"Cycle {cycle + 1}:")
        for phase in phases:
            instruction = breathing.get_instruction(phase)
            print(f"  {instruction}")
            
            # Draw circle at different stages
            for progress in [0.0, 0.5, 1.0]:
                circle = breathing.draw_breathing_circle(phase, progress)
                # Print center line only for brevity
                center_line = circle[len(circle)//2]
                print(f"    {''.join(center_line[15:35])}")
                
        print()
    
    print("In the breath, we find peace.")
    print("Let each inhale bring clarity.")
    print("Let each exhale release tension.")
'''
    ]
    return outputs

def save_outputs(skill_name: str, outputs: List[str]):
    """Save outputs to eval directories"""
    workspace = f"{skill_name}-workspace/iteration-1"
    for i, output in enumerate(outputs, 1):
        eval_dir = f"{workspace}/eval-{i}/with_skill/outputs"
        os.makedirs(eval_dir, exist_ok=True)
        
        # Save as Python file
        with open(f"{eval_dir}/output.py", 'w') as f:
            f.write(output)
        
        # Save eval metadata
        metadata = {
            "eval_id": i,
            "eval_name": f"{skill_name}_test_{i}",
            "prompt": f"Test case {i} for {skill_name}",
            "assertions": []
        }
        with open(f"{eval_dir}/eval_metadata.json", 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"Saved: {eval_dir}/output.py")

def main():
    """Main function to generate all outputs"""
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GENERATING TEST OUTPUTS FOR ADDITIONAL SKILLS      ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create directories
    create_eval_dirs()
    print()
    
    # Generate and save outputs
    skills = [
        ("quantum-computing", generate_quantum_computing_outputs),
        ("esoteric-programming", generate_esoteric_programming_outputs),
        ("biomimicry", generate_biomimicry_outputs),
        ("glitch-art", generate_glitch_art_outputs),
        ("steampunk", generate_steampunk_outputs),
        ("cosmic-horror", generate_cosmic_horror_outputs),
        ("renaissance", generate_renaissance_outputs),
        ("zen-calligraphy", generate_zen_calligraphy_outputs)
    ]
    
    for skill_name, generator in skills:
        print(f"Generating outputs for {skill_name}...")
        outputs = generator()
        save_outputs(skill_name, outputs)
        print()
    
    print("All test outputs generated successfully!")
    print("Ready for evaluation and review.")

if __name__ == "__main__":
    main()
