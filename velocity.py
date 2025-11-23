import matplotlib.pyplot as plt
import pandas as pd

filename = 'Outputs/50-5.0-1.0-4.0.dat'
timestep_size = 0.001
smoothing_window = 15             
crossing_threshold = 0

def parse_lammps_log(file_path):
    data = []
    start_reading = False
    with open(file_path, 'r') as f:
        for line in f:
            cols = line.split()
            if "Step" in cols and "c_min_x" in cols:
                start_reading = True
                headers = cols
                continue
            if start_reading and (len(cols) == 0 or not cols[0].replace('.', '', 1).isdigit()):
                break
            if start_reading:
                try:
                    data.append([float(x) for x in cols])
                except ValueError:
                    continue
    return pd.DataFrame(data, columns=headers)

# --- 1. Load and Process ---
df = parse_lammps_log(filename)
df['Time'] = df['Step'] * timestep_size
df['Velocity'] = df['c_min_x'].diff() / df['Time'].diff()
df['Velocity_Smooth'] = df['Velocity'].rolling(window=smoothing_window, center=True).mean()

# --- 2. Find Crossing Time ---
# Find the first row where the tail position > threshold
crossed_row = df[df['c_min_x'] > crossing_threshold].head(1)

if not crossed_row.empty:
    crossing_time = crossed_row['Time'].values[0]
    print(f"Polymer crossed at Time: {crossing_time}")
else:
    crossing_time = None
    print("Polymer did not cross the threshold in this file.")

# --- 3. Plot ---
plt.figure(figsize=(10, 6))

# Smoothed Velocity
plt.plot(df['Time'], df['Velocity_Smooth'], color='red', linewidth=2.5, label='Trend')

# Vertical Crossing Line
if crossing_time:
    plt.axvline(x=crossing_time, color='blue', linestyle='--', linewidth=2, label=f'Crossed (t={crossing_time:.1f})')
    
    # Optional: Add text label next to line
    plt.text(crossing_time, plt.ylim()[1]*0.8, '  End of Translocation', color='blue', fontsize=10, va='center')

plt.title('Polymer Translocation Velocity', fontsize=16)
plt.xlabel('Time', fontsize=14)
plt.ylabel('Velocity', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('velocity_vs_time.png', dpi=300)
plt.show()