'''
LMC INSTRUCTION SET
ADD <x>: Adds the value x to the accumulator - DONE
SUB <x>: Subtracts the value x from the accumulator - DONE
STO <x>: Stores the accumulator's value in a specified address x - DONE
LDA <x>: Loads a value/address <x> into the accumulator - DONE
BRU <x>: Unconditionally jumps to a specified address x - DONE
BRZ <x>: If the value in the accumulator is 0, jump to a specified address x - DONE
BRP <x>: If the value in the accumulator is positive, jump to a specified address - DONE
INP <x>: Copy an input (from the input box) to the accumulator (unless specified otherwise as x) - DONE
OUT <x>: Copy the value in the accumulator (or a stated memory/variable location as x) to the output box - DONE
HLT: Ends the program - DONE
<x> DAT: Creates a variable x that can be accessed by the program - DONE
'''

instruction_list = []
accumulator = 0
variables = {}
memory = ["#0" for i in range(100)]
instError = Exception("Instruction was malformed")
HLT = False
PC = 0

def populate_variables(variables_dict, instructions):
    split = [inst.split() for inst in instructions]

    labels = {parts[0] : address
              for address, parts in enumerate(split)
              if len(parts) > 1 and parts[1] == "DAT"}

    new_instructions = []
    for inst, parts in zip(instructions, split):
        if len(parts) > 1 and parts[1] == "DAT":
            value = parts[2] if len(parts) > 2 else "0"
            if value in labels:
                value = str(labels[value])
            variables_dict[parts[0]] = "#" + value.removeprefix("#")
        else:
            new_instructions.append(inst)

    return [variables_dict, new_instructions]


def identify_operand_type(variables_dict, storage, opa):
    if not opa:
        return "Invalid"

    if opa[0] == "#":
        try:
            int(opa[1:])
            return "Numeric"
        except ValueError:
            return "Invalid"
    elif opa in variables_dict:
        return "DAT"
    elif opa.isnumeric() and len(storage) > int(opa) >= 0:
        return "Address"
    else:
        return "Invalid"


# Information at a DAT location might point to another DAT/memory location
# This may loop
# Find the value at a DAT location
# If not numeric, recursively call the function
# If a value repeats, raise an error

def explore_path(variables_dict, storage, opa, check_loop=None):

    if check_loop is None:
        check_loop = []

    operand_type = identify_operand_type(variables_dict, storage, opa)

    match operand_type:
        case "Numeric":
            return int(opa[1:])
        case "Invalid":
            raise instError
        case "Address":
            if opa in check_loop:
                raise instError
            check_loop.append(opa)
            return explore_path(variables_dict, storage, storage[int(opa)], check_loop)
        case "DAT":
            if opa in check_loop:
                raise instError
            check_loop.append(opa)
            return explore_path(variables_dict, storage, variables_dict[opa], check_loop)

def load_instructions_from_file(file, variables_dict, instructions):
    with open(file) as f:
        for line in f:
            line_split = line.split()
            if not line_split:
                continue
            if len(line_split) > 1:
                instructions.append(" ".join(line_split[:3]))
            else:
                instructions.append(line_split[0])
    return populate_variables(variables_dict, instructions)

def load_files() -> str:
    import os
    files = []
    for file in os.listdir():
        if file.endswith(".txt"):
            files.append(file)
    print(f"Choose a file: ")
    for i in range(len(files)):
        print(f" {i}. {files[i]}")
    choice = int(input(f"Enter a file number (0-{len(files)-1}): "))
    print(f"Running file No. {choice}, {files[choice]}")
    return files[choice]

variables, instruction_list = load_instructions_from_file(load_files(), variables, instruction_list)


while not HLT:
    next_pc = None
    instruction = instruction_list[PC]
    decoded_instruction = instruction.split()
    if decoded_instruction[0] == "HLT":
        HLT = True
    else:
        operator = decoded_instruction[0]
        operand = decoded_instruction[1] if len(decoded_instruction) > 1 else None
        opa_type = identify_operand_type(variables, memory, operand)
        match operator:
            case "ADD":
                match opa_type:
                    case "Numeric":
                        accumulator += int(operand[1:])
                    case "DAT":
                        accumulator += explore_path(variables, memory, operand)
                    case "Address":
                        accumulator += explore_path(variables, memory, operand)
                    case "Invalid":
                        raise instError
            case "SUB":
                match opa_type:
                    case "Numeric":
                        accumulator -= int(operand[1:])
                    case "DAT":
                        accumulator -= explore_path(variables, memory, operand)
                    case "Address":
                        accumulator -= explore_path(variables, memory, operand)
                    case "Invalid":
                        raise instError
            case "STO":
                match opa_type:
                    case "Numeric":
                        raise instError
                    case "DAT":
                        variables[f"{operand}"] = f"#{accumulator}"
                    case "Address":
                        memory[int(operand)] = f"#{accumulator}"
                    case "Invalid":
                        raise instError
            case "LDA":
                match opa_type:
                    case "Numeric":
                        accumulator = int(operand[1:])
                    case "DAT":
                        accumulator = explore_path(variables, memory, operand)
                    case "Address":
                        accumulator = explore_path(variables, memory, operand)
                    case "Invalid":
                        raise instError
            case "BRU":
                if operand.isnumeric() and 0 <= int(operand) < len(instruction_list):
                    next_pc = int(operand)
                else:
                    raise instError
            case "BRZ":
                if accumulator == 0:
                    if operand.isnumeric() and 0 <= int(operand) < len(instruction_list):
                        next_pc = int(operand)
                    else:
                        raise instError
                else:
                    pass
            case "BRP":
                if accumulator > 0:
                    if operand.isnumeric() and 0 <= int(operand) < len(instruction_list):
                        next_pc = int(operand)
                    else:
                        raise instError
                else:
                    pass
            case "INP":
                if operand is None:
                    try:
                        accumulator = int(input(">"))
                    except ValueError:
                        raise instError
                else:
                    match opa_type:
                        case "DAT":
                            try:
                                variables[operand] = f"#{int(input('>'))}"
                            except ValueError:
                                raise instError
                        case "Address":
                            try:
                                memory[int(operand)] = f"#{int(input('>'))}"
                            except ValueError:
                                raise instError
                        case _:
                            raise instError
            case "OUT":
                if operand is None:
                    print(accumulator)
                else:
                    print(explore_path(variables, memory, operand))
            case _:
                raise instError
    if not HLT:
        if next_pc is None:
            PC += 1
        else:
            PC = next_pc