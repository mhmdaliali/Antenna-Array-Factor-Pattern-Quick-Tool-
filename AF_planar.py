import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, TextBox
from mpl_toolkits.mplot3d import Axes3D

def calculate_array_factor(theta, phi, Nx, Ny, dx, dy):
    """
    Calculate the array factor for a planar array
    
    Parameters:
    - theta: elevation angle (radians)
    - phi: azimuth angle (radians)
    - Nx: number of elements along x-axis
    - Ny: number of elements along y-axis
    - dx: element spacing along x in wavelengths
    - dy: element spacing along y in wavelengths
    
    Returns:
    - Array factor (normalized)
    """
    k = 2 * np.pi  # wavenumber (wavelength = 1)
    
    # Calculate the array factor
    AF = np.zeros_like(theta, dtype=complex)
    
    for m in range(Nx):
        for n in range(Ny):
            # Position of each element
            x_mn = m * dx
            y_mn = n * dy
            
            # Phase contribution from each element
            psi = k * (x_mn * np.sin(theta) * np.cos(phi) + 
                      y_mn * np.sin(theta) * np.sin(phi))
            
            AF += np.exp(1j * psi)
    
    # Normalize
    AF_mag = np.abs(AF) / (Nx * Ny)
    
    return AF_mag

def plot_pattern(Nx, Ny, dx, dy):
    """
    Plot the radiation pattern in XZ and YZ planes
    """
    # Angular resolution - full circle
    theta = np.linspace(-np.pi, np.pi, 721)
    
    # XZ plane (phi = 0)
    phi_xz = 0
    AF_xz = calculate_array_factor(theta, phi_xz, Nx, Ny, dx, dy)
    
    # YZ plane (phi = 90 degrees)
    phi_yz = np.pi / 2
    AF_yz = calculate_array_factor(theta, phi_yz, Nx, Ny, dx, dy)
    
    # Convert to dB
    AF_xz_dB = 20 * np.log10(AF_xz + 1e-10)
    AF_yz_dB = 20 * np.log10(AF_yz + 1e-10)
    
    # Normalize to 0 dB max
    AF_xz_dB = AF_xz_dB - np.max(AF_xz_dB)
    AF_yz_dB = AF_yz_dB - np.max(AF_yz_dB)
    
    return theta, AF_xz_dB, AF_yz_dB

# Create the figure and subplots
fig = plt.figure(figsize=(14, 6))

# XZ plane subplot (left)
ax1 = plt.subplot(121, projection='polar')
ax1.set_theta_zero_location('N')
ax1.set_theta_direction(1)  # Clockwise
ax1.set_title('XZ Plane (φ = 0°)', pad=20, fontsize=12, fontweight='bold')
ax1.set_ylim([-40, 0])
ax1.set_yticks(np.arange(-40, 1, 10))
ax1.set_ylabel('Gain (dB)', labelpad=30)
# Set custom angle labels: 0, 90, 180, -90 (equivalent to 270)
ax1.set_xticks(np.array([0, np.pi/2, np.pi, 3*np.pi/2]))
ax1.set_xticklabels(['0°', '90°', '180°', '-90°'])
ax1.grid(True)

# YZ plane subplot (right)
ax2 = plt.subplot(122, projection='polar')
ax2.set_theta_zero_location('N')
ax2.set_theta_direction(1)  # Clockwise
ax2.set_title('YZ Plane (φ = 90°)', pad=20, fontsize=12, fontweight='bold')
ax2.set_ylim([-40, 0])
ax2.set_yticks(np.arange(-40, 1, 10))
ax2.set_ylabel('Gain (dB)', labelpad=30)
# Set custom angle labels: 0, 90, 180, -90 (equivalent to 270)
ax2.set_xticks(np.array([0, np.pi/2, np.pi, 3*np.pi/2]))
ax2.set_xticklabels(['0°', '90°', '180°', '-90°'])
ax2.grid(True)

# Initial parameters
Nx_init = 4
Ny_init = 4
dx_init = 0.5
dy_init = 0.5

# Initial plot
theta, AF_xz_dB, AF_yz_dB = plot_pattern(Nx_init, Ny_init, dx_init, dy_init)
line1, = ax1.plot(theta, AF_xz_dB, 'b-', linewidth=2)
line2, = ax2.plot(theta, AF_yz_dB, 'r-', linewidth=2)

# Adjust layout to make room for sliders
plt.subplots_adjust(bottom=0.35)

# Create sliders
ax_Nx = plt.axes([0.15, 0.20, 0.3, 0.03])
ax_Ny = plt.axes([0.15, 0.15, 0.3, 0.03])
ax_dx = plt.axes([0.15, 0.10, 0.3, 0.03])
ax_dy = plt.axes([0.15, 0.05, 0.3, 0.03])

slider_Nx = Slider(ax_Nx, 'Nx', 1, 16, valinit=Nx_init, valstep=1)
slider_Ny = Slider(ax_Ny, 'Ny', 1, 16, valinit=Ny_init, valstep=1)
slider_dx = Slider(ax_dx, 'dx (λ)', 0.1, 2.0, valinit=dx_init, valfmt='%.2f')
slider_dy = Slider(ax_dy, 'dy (λ)', 0.1, 2.0, valinit=dy_init, valfmt='%.2f')

# Text box for displaying array info
ax_text = plt.axes([0.60, 0.05, 0.30, 0.20])
ax_text.axis('off')
info_text = ax_text.text(0.05, 0.9, '', transform=ax_text.transAxes, 
                         fontsize=10, verticalalignment='top',
                         family='monospace',
                         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

def update_info_text(Nx, Ny, dx, dy):
    """Update the information text box"""
    array_size_x = (Nx - 1) * dx
    array_size_y = (Ny - 1) * dy
    total_elements = Nx * Ny
    
    info = f"Array Configuration:\n"
    info += f"─────────────────────\n"
    info += f"Elements: {Nx} × {Ny} = {total_elements}\n"
    info += f"Spacing: dx = {dx:.2f}λ, dy = {dy:.2f}λ\n"
    info += f"Array size: {array_size_x:.2f}λ × {array_size_y:.2f}λ\n"
    info += f"\nNo phase steering\n"
    info += f"Uniform amplitude"
    
    info_text.set_text(info)

# Update function
def update(val):
    Nx = int(slider_Nx.val)
    Ny = int(slider_Ny.val)
    dx = slider_dx.val
    dy = slider_dy.val
    
    theta, AF_xz_dB, AF_yz_dB = plot_pattern(Nx, Ny, dx, dy)
    
    line1.set_ydata(AF_xz_dB)
    line2.set_ydata(AF_yz_dB)
    
    update_info_text(Nx, Ny, dx, dy)
    
    fig.canvas.draw_idle()

# Connect sliders to update function
slider_Nx.on_changed(update)
slider_Ny.on_changed(update)
slider_dx.on_changed(update)
slider_dy.on_changed(update)

# Initial info text
update_info_text(Nx_init, Ny_init, dx_init, dy_init)

# Add a title to the figure
fig.suptitle('Planar Array Factor - Radiation Pattern', 
             fontsize=14, fontweight='bold', y=0.98)

plt.show()