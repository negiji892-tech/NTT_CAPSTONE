# Nand to Tetris - I (ETCCNT301) - Capstone: Make the Computer Draw a Box
**Name:** Ankur Negi <br> **Roll No:** 2501010236 <br> **K:** 36

| Item | Calculation | Result |
|---|---|---|
| Box start row | K | row 36 |
| Box height | fixed | 20 rows (36-55) |
| Box width | 16 x ((36 mod 4)+1) = 16 x 1 | 16 pixels = 1 word |
| First screen address | 16384 + 32 x 36 | 17536 |
| Extra assembler feature | 36 mod 3 = 0 | Save labels and variables in symbols.txt |

## Files
CPU.hdl, Memory.hdl, Computer.hdl (Part A) | assembler.py (Part B) | Box.asm, Box.hack, symbols.txt (Part C)

## Run
`python assembler.py Box.asm` -> writes Box.hack and symbols.txt.
Load Box.hack in the CPU Emulator, press a key: box appears; release: it disappears.

## Viva quick changes
Move box: change 17536 to 16384 + 32 x newRow. Height: change @20. Width: add `A=A+1` / `M=D` after the `M=D` in ROW.
