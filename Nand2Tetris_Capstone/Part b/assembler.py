import sys
import re

# Hack Assembly predefined symbols
symbols = {
    "SP": 0, "LCL": 1, "ARG": 2,
    "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    symbols["R" + str(i)] = i


# Destination codes
dest = {
    "": "000", "M": "001", "D": "010",
    "MD": "011", "A": "100",
    "AM": "101", "AD": "110", "AMD": "111"
}

# Jump codes
jump = {
    "": "000", "JGT": "001", "JEQ": "010",
    "JGE": "011", "JLT": "100",
    "JNE": "101", "JLE": "110", "JMP": "111"
}

# Computation codes
comp = {
    "0": "0101010", "1": "0111111",
    "-1": "0111010", "D": "0001100",
    "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001",
    "!M": "1110001", "-D": "0001111",
    "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111",
    "M+1": "1110111", "D-1": "0001110",
    "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}


def error(line, message):
    print(f"Error: Line {line}: {message}")
    sys.exit(1)


def clean_file(filename):
    instructions = []

    with open(filename, "r") as file:
        for line_no, line in enumerate(file, 1):
            line = line.split("//")[0].strip()

            if line:
                instructions.append((line, line_no))

    return instructions


def first_pass(instructions):
    address = 0

    for line, line_no in instructions:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                error(line_no, "Invalid label")

            if label in symbols:
                error(line_no, "Duplicate or reserved label")

            symbols[label] = address

        else:
            address += 1


def second_pass(instructions):
    output = []
    next_variable = 16

    for line, line_no in instructions:

        if line.startswith("(") and line.endswith(")"):
            continue

        # A-instruction
        if line.startswith("@"):
            value = line[1:]

            if value.isdigit():
                number = int(value)

            else:
                if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", value):
                    error(line_no, "Invalid instruction")

                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1

                number = symbols[value]

            if number < 0 or number > 32767:
                error(line_no, "Address out of range")

            output.append(format(number, "016b"))

        # C-instruction
        else:
            try:
                if line.count("=") > 1 or line.count(";") > 1:
                    error(line_no, "Invalid instruction")

                if ";" in line:
                    left, j = line.split(";")
                else:
                    left, j = line, ""

                if "=" in left:
                    d, c = left.split("=")
                else:
                    d, c = "", left

                if d not in dest or c not in comp or j not in jump:
                    error(line_no, "Invalid instruction")

                binary = "111" + comp[c] + dest[d] + jump[j]
                output.append(binary)

            except ValueError:
                error(line_no, "Invalid instruction")

    return output


def assemble(filename):
    instructions = clean_file(filename)

    first_pass(instructions)
    machine_code = second_pass(instructions)

    output_file = filename.rsplit(".", 1)[0] + ".hack"

    with open(output_file, "w") as file:
        file.write("\n".join(machine_code) + "\n")

    print("Assembly successful!")
    print("Output file:", output_file)
    print("Total instructions:", len(machine_code))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
    else:
        try:
            assemble(sys.argv[1])
        except FileNotFoundError:
            print("Error: Input file not found")