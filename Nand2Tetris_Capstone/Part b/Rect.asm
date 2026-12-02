@R0
D=M
@n
M=D
@SCREEN
D=A
@addr
M=D

(LOOP)
@n
D=M
@END
D;JEQ

@addr
A=M
M=-1

@32
D=A
@addr
M=D+M

@n
M=M-1
@LOOP
0;JMP

(END)
@END
0;JMP