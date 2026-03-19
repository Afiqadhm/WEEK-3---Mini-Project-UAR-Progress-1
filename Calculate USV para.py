import numpy as np
import matplotlib.pyplot as plt

# --- 1. DESIGN INPUTS ---
L = 0.2        # Length (m) 
b = 0.16        # Breadth (m)
H = 0.07       # Total Height (m)
mass = 0.95  # Total Mass (kg)
rho = 1000.0   # Pool water density (kg/m^3)
KG = 0.025      # Center of Gravity from keel (m)

# --- 2. HYDROSTATIC CALCULATIONS ---
# Draft (d) = mass / (rho * L * b)
d = mass / (rho * L * b)

# Center of Buoyancy (KB) = d / 2
KB = d / 2

# Second Moment of Area (I) = (L * b^3) / 12
I = (L * (b**3)) / 12

# Submerged Volume (V)
V = L * b * d

# Metacentric Radius (BM) = I / V
BM = I / V

# Vertical Distance BG
BG = KG - KB

# Metacentric Height (GM)
GM = BM - BG

# --- 3. RESULTS OUTPUT ---
print("-" * 30)
print(f"USV STABILITY REPORT")
print("-" * 30)
print(f"Draft (d):           {d:.3f} m")
print(f"KB:                  {KB:.3f} m")
print(f"BM:                  {BM:.3f} m")
print(f"KG:                  {KG:.3f} m")
print(f"GM:                  {GM:.3f} m")
print(f"Status:              {'STABLE' if GM > 0 else 'UNSTABLE'}")
print("-" * 30)

# --- 4. SENSITIVITY ANALYSIS (Visualizing GM vs. Hull Width) ---
widths = np.linspace(0.1, 0.3, 50) # Testing widths from 1m to 4m
gm_values = []

for width in widths:
    # Recalculate d and BM for each width
    d_temp = mass / (rho * L * width)
    KB_temp = d_temp / 2
    I_temp = (L * (width**3)) / 12
    V_temp = L * width * d_temp
    BM_temp = I_temp / V_temp
    GM_temp = BM_temp - (KG - KB_temp)
    gm_values.append(GM_temp)

plt.figure(figsize=(10, 6))
plt.plot(widths, gm_values, label='Metacentric Height (GM)', color='blue')
plt.axhline(0, color='red', linestyle='--', label='Stability Threshold (GM=0)')
plt.title('Effect of Hull Width (b) on Stability (GM)')
plt.xlabel('Hull Width (m)')
plt.ylabel('GM (m)')
plt.grid(True)
plt.legend()
plt.show()