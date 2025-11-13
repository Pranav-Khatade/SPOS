mnt = []   # Macro Name Table
mdt = []   # Macro Definition Table

print("Enter the macro code (type 'END' to finish):")

line = input().strip()

while line != "END":
    if line == "MACRO":
        name = input("Macro name: ").strip()
        mnt.append([name, len(mdt)+1])  # pointer to MDT start
        line = input().strip()
        while line != "MEND":
            mdt.append(line)
            line = input().strip()
        mdt.append("MEND")
    line = input().strip()

print("\nMNT (Macro Name Table):")
print("Name\tMDT Index")
for i in range(len(mnt)):
    print(mnt[i][0], "\t", mnt[i][1])

print("\nMDT (Macro Definition Table):")
for i in range(len(mdt)):
    print(i+1, "\t", mdt[i])

# 💡 Pass 1 of a Macro Processor
# This code simulates the first pass of a two-pass macro processor, which is responsible for defining and storing macros.
#
# ## 1. The Core Idea: Macro Definition and Storage
# * **Goal:** Identify all macro definitions in the source code and store their names and body in dedicated tables.
# * **Output:** Creates two key tables that will be used during the second pass (macro expansion).
#
# ## 2. Key Tables
# * **MNT (Macro Name Table):** Stores the name of each macro and a pointer to where its definition begins in the MDT.
# * **MDT (Macro Definition Table):** Stores the actual body (sequence of instructions) that makes up the macro.
#
# ## 3. Algorithm Flow (Pass 1)
# 1. **Search for 'MACRO':** The processor reads lines until it encounters the `MACRO` directive, which signals the start of a definition.
# 2. **Process Definition:**
#    * Read the **Macro Name** and add it to the **MNT** along with the current starting index of the MDT.
#    * Read the lines that follow, adding them sequentially to the **MDT**.
# 3. **Search for 'MEND':** The definition ends when the `MEND` directive is encountered. `MEND` is also added to the MDT as a delimiter.
# 4. **Continue:** The processor resumes searching for the next `MACRO` definition until the end of the input (`END`).

# ----------------------------------------------------------------------
# 📝 Pass 1 Macro Processor Input Values
# ----------------------------------------------------------------------
# Input Sequence:
#
# 1. Enter the macro code (type 'END' to finish):
#    -> MACRO
# 2. Macro name:
#    -> ADD
# 3. Next instruction line:
#    -> A 1, &X
# 4. Next instruction line:
#    -> L 2, &Y
# 5. Next instruction line:
#    -> MEND
# 6. Next line (outside macro definition):
#    -> MACRO
# 7. Macro name:
#    -> SUB
# 8. Next instruction line:
#    -> S 3, &X
# 9. Next instruction line:
#    -> MEND
# 10. Next line (outside macro definition):
#     -> END
#
# ----------------------------------------------------------------------
# 📊 Expected Output (Macro Tables)
# ----------------------------------------------------------------------
#
# MNT (Macro Name Table):
# Name  MDT Index
# ADD    1
# SUB    4
#
# MDT (Macro Definition Table):
# 1      A 1, &X
# 2      L 2, &Y
# 3      MEND
# 4      S 3, &X
# 5      MEND
#
# ----------------------------------------------------------------------
# 🧠 Explanation of Output
# ----------------------------------------------------------------------
# 1. The first macro, 'ADD', starts at MDT index 1 (the first line).
# 2. The second macro, 'SUB', starts immediately after the 'MEND' of 'ADD', which is MDT index 4.
# 3. Both the instructions and the 'MEND' lines are stored sequentially in the MDT.