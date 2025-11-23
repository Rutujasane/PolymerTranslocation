import matplotlib.pyplot as plt
import pandas as pd

file_small = 'Outputs/50-2.0-3.0-2.5.dat'  # The 2.5 sigma pore
file_large = 'Outputs/50-2.0-3.0-4.5.dat'  # The 4.5 sigma pore

timestep_size = 0.001

def parse_lammps_log(file_path):
    """
    Robust parser for LAMMPS log files.
    Reads data starting from the line containing 'Step' and 'c_min_x'.
    """
    data = []
    start_reading = False
    
    try:
        with open(file_path, 'r') as f:
            for line in f:
                cols = line.split()
                
                # Check for the header
                if "Step" in cols and "c_min_x" in cols:
                    start_reading = True
                    headers = cols
                    continue
                
                # Stop reading if we hit the end loop info
                if start_reading and (len(cols) == 0 or not cols[0].replace('.', '', 1).isdigit()):
                    break
                    
                if start_reading:
                    try:
                        # Convert to float, ignore non-numeric lines
                        data.append([float(x) for x in cols])
                    except ValueError:
                        continue
                        
        return pd.DataFrame(data, columns=headers)
    except FileNotFoundError:
        print(f"Error: Could not find file {file_path}")
        return pd.DataFrame()

# --- 1. Load Data ---
print("Reading files...")
df_small = parse_lammps_log(file_small)
df_large = parse_lammps_log(file_large)

# Check if data loaded correctly
if df_small.empty or df_large.empty:
    print("Error: One or both files are empty or missing.")
    exit()

# --- 2. Process Data ---
# Convert Steps to Time
df_small['Time'] = df_small['Step'] * timestep_size
df_large['Time'] = df_large['Step'] * timestep_size

# Filter to show only the "Crossing" phase (e.g., from x > -5.0 to x < 4.0)
# This makes the graph zoom in on the important part
limit_min = -5.0
limit_max = 4.0

df_small = df_small[(df_small['c_min_x'] > limit_min) & (df_small['c_min_x'] < limit_max)]
df_large = df_large[(df_large['c_min_x'] > limit_min) & (df_large['c_min_x'] < limit_max)]

# --- 3. Plotting ---
plt.figure(figsize=(10, 7))

# Plot Large Pore (Red - The Jammed One)
plt.plot(df_large['Time'], df_large['c_min_x'], color='red', linewidth=2.5, 
         label=r'Large Pore ($4.5\sigma$)')

# Plot Small Pore (Blue - The Clean One)
plt.plot(df_small['Time'], df_small['c_min_x'], color='blue', linewidth=2.5, 
         linestyle='--', label=r'Small Pore ($2.5\sigma$)')

# Add the "Finish Line"
plt.axhline(y=2.0, color='black', linewidth=1.5, linestyle=':', label='Clearance Distance ($x=2.0$)')

# Graph Formatting
plt.title('Effect of Pore Size: Evidence of Crowder Jamming', fontsize=16)
plt.xlabel(r'Time ($\tau$)', fontsize=14)
plt.ylabel(r'Polymer Tail Position ($x_{min}$)', fontsize=14)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, alpha=0.3)

text_str = r'Crowder Size ($C_{size}$) = 3.0 $\sigma$'
plt.text(0.95, 0.05, text_str, transform=plt.gca().transAxes,
         fontsize=14, verticalalignment='bottom', horizontalalignment='right',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9, edgecolor='gray'))

plt.tight_layout()
plt.savefig('pore_size.png', dpi=300)
print("Plot saved as pore_size.png")
plt.show()