# 11 KERNEL REGISTERS
Implement kernel/registers.py: 888-register prime-indexed file.
7 classes: Ground(2), Sensor(3), Gate(5), Affect(11),
Exec(31), Self(127), Observer(709). Ring-based access control.
Special regs: RD, PC, BS, AR, SR, GM, FQ, VA, CF, PM, TS.
RegisterFile class: read(), write(), depth-gated access.
