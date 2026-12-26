import qiskit,qiskit_aer,pennylane
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Printing the versions of imported Qiskit, Qiskit_aer, Pennylane
print("Qiskit",qiskit.__version__)
print("Qiskit_Aer",qiskit_aer.__version__)
print("PennyLane",pennylane.__version__)

qc = QuantumCircuit(1,1)
qc.h(0)
qc.measure(0,0)
counts = AerSimulator().run(qc,shots = 1000).result().get_counts()
print(counts)