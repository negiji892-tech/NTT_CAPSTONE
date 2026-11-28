#!/usr/bin/env python3
"""Hack assembler - Ankur Negi, Roll 2501010236, K = 36.
K mod 3 = 0  ->  extra feature: save all labels and variables with their
                 addresses in symbols.txt.
Usage: python assembler.py File.asm   (writes File.hack)
"""
import sys

COMP = {
    '0': '0101010', '1': '0111111', '-1': '0111010',
    'D': '0001100', 'A': '0110000', '!D': '0001101', '!A': '0110001',
    '-D': '0001111', '-A': '0110011', 'D+1': '0011111', 'A+1': '0110111',
    'D-1': '0001110', 'A-1': '0110010', 'D+A': '0000010', 'D-A': '0010011',
    'A-D': '0000111', 'D&A': '0000000', 'D|A': '0010101',
    'M': '1110000', '!M': '1110001', '-M': '1110011', 'M+1': '1110111',
    'M-1': '1110010', 'D+M': '1000010', 'D-M': '1010011', 'M-D': '1000111',
    'D&M': '1000000', 'D|M': '1010101',
}
DEST = {'': '000', 'M': '001', 'D': '010', 'MD': '011',
        'A': '100', 'AM': '101', 'AD': '110', 'AMD': '111'}
JUMP = {'': '000', 'JGT': '001', 'JEQ': '010', 'JGE': '011',
        'JLT': '100', 'JNE': '101', 'JLE': '110', 'JMP': '111'}

SYMBOLS = {'SP': 0, 'LCL': 1, 'ARG': 2, 'THIS': 3, 'THAT': 4,
           'SCREEN': 16384, 'KBD': 24576}
for i in range(16):
    SYMBOLS['R%d' % i] = i


LABELS = {}
VARIABLES = {}


class AsmError(Exception):
    pass


def clean(line):
    """Remove comment and all whitespace."""
    return ''.join(line.split('//')[0].split())


def valid_symbol(s):
    if not s or s[0].isdigit():
        return False
    return all(c.isalnum() or c in '_.$:' for c in s)


def first_pass(lines, errors):
    """Record labels; return list of (line_no, instruction)."""
    instrs, rom = [], 0
    for no, raw in enumerate(lines, 1):
        line = clean(raw)
        if not line:
            continue
        if line.startswith('('):
            if not line.endswith(')') or not valid_symbol(line[1:-1]):
                errors.append('Line %d: invalid label "%s"' % (no, line))
                continue
            name = line[1:-1]
            if name in SYMBOLS and name not in ():
                errors.append('Line %d: label "%s" already defined' % (no, name))
                continue
            SYMBOLS[name] = rom
            LABELS[name] = rom
        else:
            instrs.append((no, line))
            rom += 1
    return instrs


def assemble_a(no, line, state):
    sym = line[1:]
    if not sym:
        raise AsmError('Line %d: empty A-instruction "@"' % no)
    if sym.isdigit():
        val = int(sym)
        if val > 32767:
            raise AsmError('Line %d: address %d too large (max 32767)' % (no, val))
    else:
        if not valid_symbol(sym):
            raise AsmError('Line %d: invalid symbol "%s"' % (no, sym))
        if sym not in SYMBOLS:
            SYMBOLS[sym] = state['next_var']
            VARIABLES[sym] = state['next_var']
            state['next_var'] += 1
        val = SYMBOLS[sym]
    return format(val, '016b')


def assemble_c(no, line):
    dest, jump, comp = '', '', line
    if '=' in line:
        dest, comp = line.split('=', 1)
    if ';' in comp:
        comp, jump = comp.split(';', 1)
    if dest not in DEST:
        raise AsmError('Line %d: invalid destination "%s"' % (no, dest))
    if comp not in COMP:
        raise AsmError('Line %d: invalid instruction "%s"' % (no, line))
    if jump not in JUMP:
        raise AsmError('Line %d: invalid jump "%s"' % (no, jump))
    return '111' + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(lines):
    errors, state = [], {'next_var': 16}
    instrs = first_pass(lines, errors)
    out = []
    for no, line in instrs:
        try:
            out.append(assemble_a(no, line, state) if line[0] == '@'
                       else assemble_c(no, line))
        except AsmError as e:
            errors.append(str(e))
    return out, errors


def write_symbols(path):
    """Extra feature (K mod 3 = 0): save labels and variables to symbols.txt."""
    with open(path, 'w') as f:
        f.write('# Labels (ROM addresses)\n')
        for n, a in sorted(LABELS.items(), key=lambda x: x[1]):
            f.write('%s = %d\n' % (n, a))
        f.write('\n# Variables (RAM addresses)\n')
        for n, a in sorted(VARIABLES.items(), key=lambda x: x[1]):
            f.write('%s = %d\n' % (n, a))


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith('.asm'):
        print('Usage: python assembler.py File.asm')
        sys.exit(1)
    path = sys.argv[1]
    try:
        with open(path) as f:
            lines = f.read().splitlines()
    except OSError as e:
        print('Cannot open file: %s' % e)
        sys.exit(1)
    out, errors = assemble(lines)
    if errors:
        for e in errors:
            print(e)
        print('Assembly failed: %d error(s). No .hack file written.' % len(errors))
        sys.exit(1)
    with open(path[:-4] + '.hack', 'w') as f:
        f.write('\n'.join(out) + '\n')
    write_symbols('symbols.txt')
    print('OK: %d instructions written to %s.hack, symbols saved to symbols.txt' % (len(out), path[:-4]))


if __name__ == '__main__':
    main()
