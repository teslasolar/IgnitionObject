# ASS-OS Irrational Kernel Package
# Prime-Recursive Microkernel | phi^-1 Architecture
# Jython 2.7 | Konomi Standard
__version__ = "0.1.0"

from kernel.primes import SPINE, prime_at_depth, is_prime
from kernel.registers import RegisterFile
from kernel.opcodes import OPCODES, decode
from kernel.geometry import CymaticMode, RING_MODES
from kernel.buses import BusMatrix
from kernel.memory import MemoryMap
from kernel.interrupts import IVT
from kernel.phi import phi_orbit, PHI, PHI_INV
