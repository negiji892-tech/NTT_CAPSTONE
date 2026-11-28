// Box.asm - Ankur Negi, Roll 2501010236, K = 36
// Black box while any key is pressed, blank when released.
// Start row 36, 20 rows tall, width 16*((36 mod 4)+1) = 16 px = 1 word.
// Start address = SCREEN + 32*36 = 16384 + 1152 = 17536

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // key pressed -> black
    @color
    M=0             // no key -> white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1
(DRAW)
    @17536
    D=A
    @addr
    M=D             // addr = first word of row 36
    @20
    D=A
    @n
    M=D             // n = 20 rows
(ROW)
    @color
    D=M
    @addr
    A=M
    M=D             // the single word (16 px) of this row
    @32
    D=A
    @addr
    M=D+M           // next row
    @n
    M=M-1
    D=M
    @ROW
    D;JGT
    @LOOP
    0;JMP
