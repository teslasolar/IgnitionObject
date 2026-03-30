# 16 KERNEL ASM
Implement kernel/assembler.py: PRASM text-to-binary assembler.
Parse .asm files with mnemonic, register, immediate operands.
assemble_line() -> 64-bit word. assemble_file() -> word list.
Create programs/: perceive.asm, feel.asm, reflect.asm,
observe.asm, boot.asm. Each is a complete PRASM program.
Wire kernel commands into hept.py CLI.
