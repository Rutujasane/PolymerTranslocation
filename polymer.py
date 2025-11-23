# Generates data file for polymer
l1 = 70
b1 = 70
h1 = 0.1
lpoly = 75

positions = []
bonds = []
angles = []

# atoms
for i in range(int(-lpoly/2), int(lpoly/2)+1):
    positions.append((i, 0, 0))
natoms = len(positions)

# bonds
for a in range(1, natoms):
    bonds.append((a, a+1))

# angles
for a in range(1, natoms-1):
    angles.append((a, a+1, a+2))

with open(f"poly_{lpoly}.data", "w") as f:
    f.write("polymer_data_file\n\n")
    f.write(f"{natoms} atoms\n")
    f.write(f"{len(bonds)} bonds\n")
    f.write(f"{len(angles)} angles\n\n")

    f.write("4 atom types\n")
    f.write("1 bond types\n")
    f.write("1 angle types\n\n")

    f.write(f"{-l1} {l1} xlo xhi\n")
    f.write(f"{-b1} {b1} ylo yhi\n")
    f.write(f"{-0.1} {0.1} zlo zhi\n\n")


    f.write("Atoms\n\n")
    for i,(x,y,z) in enumerate(positions):
        f.write(f"{i+1} 1 1 {x} {y} {z}\n")

    f.write("\nBonds\n\n")
    for i,(a1,a2) in enumerate(bonds):
        f.write(f"{i+1} 1 {a1} {a2}\n")

    f.write("\nAngles\n\n")
    for i,(a1,a2,a3) in enumerate(angles):
        f.write(f"{i+1} 1 {a1} {a2} {a3}\n")
