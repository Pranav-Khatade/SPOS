# The code implements a simple **two-pass macro processor**.
# A macro processor is a program that replaces macro calls with the sequence of instructions
# they represent, a process called **macro expansion**.

class MacroProcessor:
    def __init__(self):
        # **Macro Name Table (MNT):** Stores the name of each macro and the starting index
        # of its definition in the Macro Definition Table (MDT).
        self.macro_name_table = {}
        # **Macro Definition Table (MDT):** Stores the body (definition) of each macro.
        # In this implementation, it's a dictionary mapping macro names to their definitions (list of strings).
        self.macro_definition_table = {}
        # **MDT Index (mdt_index):** A simple counter used in this implementation to calculate
        # where the next definition would *conceptually* start if MDT were a single linear array.
        # It's used here to store an 'index' in the MNT for the sake of completeness, although
        # the MDT is implemented as a dictionary in Python.
        self.mdt_index = 0

    def process_pass1(self, source_code):
        # **Pass 1: Macro Definition**
        # The primary goal of Pass 1 is to **identify and store** all macro definitions
        # in the MNT and MDT. It ignores the actual source code outside of macro definitions.
        inside_macro = False
        current_macro_name = None
        macro_definition = []
        for line in source_code:
            tokens = line.strip().split()
            if not tokens:
                continue

            # 'MACRO' signals the start of a macro definition.
            if tokens[0] == 'MACRO':
                inside_macro = True
                continue

            # 'MEND' signals the end of a macro definition.
            if inside_macro and tokens[0] == 'MEND':
                inside_macro = False
                # Store the collected definition in MDT using the macro name as the key.
                self.macro_definition_table[current_macro_name] = macro_definition[:]
                # Store the macro name and its *conceptual* starting index (mdt_index) in MNT.
                self.macro_name_table[current_macro_name] = self.mdt_index
                # Update the conceptual index for the next macro.
                self.mdt_index += len(macro_definition)
                macro_definition = []
                current_macro_name = None
                continue

            # Collect lines that are part of the current macro definition.
            if inside_macro:
                if not current_macro_name:
                    # The first token after 'MACRO' is the macro name (and formal arguments).
                    # The macro name is the first token of this line.
                    current_macro_name = tokens[0]
                # Append the entire line (which is the body/instruction) to the definition.
                macro_definition.append(line.strip())
            else:
                # Outside a macro definition, lines are ignored in Pass 1.
                pass

    def process_pass2(self, source_code):
        # **Pass 2: Macro Expansion**
        # The primary goal of Pass 2 is to **substitute** macro calls with their stored
        # definitions (i.e., perform macro expansion). It ignores the macro definition lines
        # themselves ('MACRO'/'MEND' and the body).
        output = []
        inside_macro = False # Used to skip the macro definition lines themselves
        for line in source_code:
            tokens = line.strip().split()
            if not tokens:
                continue

            # Skip the 'MACRO' and 'MEND' lines, and all lines in between, as they were
            # processed in Pass 1 and are not part of the expanded code.
            if tokens[0] == 'MACRO':
                inside_macro = True
                continue
            elif tokens[0] == 'MEND':
                inside_macro = False
                continue

            if inside_macro:
                continue # Skip the lines of the macro body

            # Process lines outside of macro definitions.
            macro_name = tokens[0]
            # Check if the current line's first token is a known macro name (a macro call).
            if macro_name in self.macro_name_table:
                # A macro call is found!
                # Retrieve the macro's definition (body) from the MDT.
                macro_def = self.macro_definition_table[macro_name]
                # The actual arguments are the tokens following the macro name.
                args = tokens[1:]
                # Expand the macro definition, substituting formal arguments with actual arguments,
                # and append the resulting lines to the output.
                output.extend(self.expand_macro(macro_def, args))
            else:
                # The line is not a macro call (e.g., a standard instruction like 'START' or 'ADD').
                # It is simply copied to the output.
                output.append(line.strip())

        return output

    def expand_macro(self, macro_def, args):
        # **Macro Expansion Logic**
        # This function takes a macro's definition (body) and the actual arguments
        # from the call, and performs argument substitution.
        expanded_lines = []
        for line in macro_def:
            # Iterate through all actual arguments provided in the macro call.
            for i, arg in enumerate(args):
                # The formal arguments in the definition are assumed to be named '&ARG1', '&ARG2', etc.
                # Replace the formal argument string with the corresponding actual argument string.
                line = line.replace(f"&ARG{i+1}", arg)
            expanded_lines.append(line)
        return expanded_lines

    def display_tables(self):
        # Utility function to print the contents of MNT and MDT after Pass 1.
        print("Macro Name Table (MNT):")
        # MNT format: Macro Name -> Conceptual MDT Index
        for name, index in self.macro_name_table.items():
            print(f"Macro Name: {name}, MDT Index: {index}")

        print("\nMacro Definition Table (MDT):")
        # MDT format: Macro Name -> List of definition lines
        for name, definition in self.macro_definition_table.items():
            print(f"Macro Name: {name}")
            for line in definition:
                print(f"\t{line}")

# --- Example Usage ---
# The source code contains macro definitions (INCR, DECR) and macro calls (INCR A, DECR B).
source_code = [
     "MACRO",
     "INCR &ARG1",
     "ADD &ARG1, ONE",
     "MEND",
     "MACRO",
     "DECR &ARG1",
     "SUB &ARG1, ONE",
     "MEND",
     "START",
     "INCR A", # Macro call
     "DECR B", # Macro call
     "END",
]
# Initialize the processor.
macro_processor = MacroProcessor()
# Run Pass 1: Definitions (Populates MNT and MDT).
macro_processor.process_pass1(source_code)
# Display the tables created.
macro_processor.display_tables()
# Run Pass 2: Expansion (Replaces macro calls with their expanded code).
expanded_code = macro_processor.process_pass2(source_code)
print("\nExpanded Source Code (Pass 2):")
# Print the final expanded code.
for line in expanded_code:
    print(line)