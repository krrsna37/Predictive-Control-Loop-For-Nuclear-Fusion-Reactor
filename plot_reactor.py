import matplotlib.pyplot as plt
import pandas as pd

# 1. Read the Black Box data
print("Reading reactor data...")
try:
    data = pd.read_csv('reactor_log.csv')
except FileNotFoundError:
    print("Error: Could not find 'reactor_log.csv'. Make sure you ran 'cargo run' first!")
    exit()

# 2. Setup the Plot (Double Axis)
fig, ax1 = plt.subplots(figsize=(12, 6))

# Plot Structure (Blue Line)
color = 'tab:blue'
ax1.set_xlabel('Time (Steps)')
ax1.set_ylabel('Structure Size (Energy)', color=color)
ax1.plot(data['Step'], data['Structure'], color=color, linewidth=2, label='Structure')
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, alpha=0.3)

# Create a second y-axis for Stability (Red Line)
ax2 = ax1.twinx()  
color = 'tab:red'
ax2.set_ylabel('Lyapunov Exponent (Stability)', color=color)
# We plot stability with a thinner line so it doesn't clutter
ax2.plot(data['Step'], data['LLE'], color=color, linewidth=0.5, alpha=0.6, label='Chaos (LLE)')
ax2.tick_params(axis='y', labelcolor=color)

# Add a "Zero Line" for Stability (The Holy Grail Line)
# Anything BELOW this green line is a stable reactor.
ax2.axhline(y=0, color='green', linestyle='--', linewidth=2, label='Stability Threshold')

# Title
plt.title('SOT-GOLD Reactor Performance: Structure vs. Stability')
fig.tight_layout()

# 3. Save the picture
print("Saving graph to 'reactor_graph.png'...")
plt.savefig('reactor_graph.png')
print("Done! Open 'reactor_graph.png' to see your reactor.")