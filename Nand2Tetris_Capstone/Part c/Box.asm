// Nand2Tetris Capstone Project
// Roll No: 2501410082
// K = 82
// Box Width = 48 pixels
// Box Height = 20 rows

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT

    @CLEAR
    0;JMP

(DRAW)
    @value
    M=-1
    @FILL
    0;JMP

(CLEAR)
    @value
    M=0

(FILL)
    @19008
    D=A
    @ptr
    M=D

    @20
    D=A
    @rows
    M=D

(ROW)
    @value
    D=M

    @ptr
    A=M
    M=D

    @ptr
    M=M+1

    @ptr
    A=M
    M=D

    @ptr
    M=M+1

    @ptr
    A=M
    M=D

    @29
    D=A
    @ptr
    M=D+M

    @rows
    M=M-1

    @ROW
    D;JGT

    @LOOP
    0;JMP