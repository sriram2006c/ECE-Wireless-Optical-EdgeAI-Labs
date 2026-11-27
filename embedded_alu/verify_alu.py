"""4-bit Multi-Mode ALU truth-table reference matching embedded_alu/alu_4bit.ino."""


def alu_4bit(a: int, b: int, mode: int) -> tuple[int, bool]:
    """Compute 4-bit ALU result and carry/borrow flag for modes 0..5."""
    a &= 0x0F
    b &= 0x0F
    if mode == 0:  # ADD
        total = a + b
        return total & 0x0F, total > 15
    if mode == 1:  # SUB
        return (a - b) & 0x0F, a < b
    if mode == 2:  # AND
        return a & b, False
    if mode == 3:  # OR
        return a | b, False
    if mode == 4:  # XOR
        return a ^ b, False
    if mode == 5:  # NOT A
        return (~a) & 0x0F, False
    return 0, False
