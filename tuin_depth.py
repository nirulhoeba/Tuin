import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from scipy.interpolate import griddata
from matplotlib.image import imread

# input mode 
aoi = "all"

# Load your image
image = imread('JR18_v6.1.png')

# Provided data points (X, Y coordinates and height Z in cm)
data = np.array([
    (2, 14, 22.5), (2, 16, 23.5), (3, 25.95, 65.5), (3, 24, 61), (3, 22, 53.5), (3, 20, 29.5),
    (4, 16, 26), (4, 17, 25), (4, 14, 23), (6.1, 0, 18), (6.1, 3, 43), (6.1, 3.5, 45),
    (6.1, 2, 30), (7, 7, 33), (7, 4.1, 48), (7, 5.2, 36), (7, 12, 26), (7, 13, 21),
    (7, 16, 25), (7.2, 20, 26.5), (7.2, 1, 26), (7.2, 22, 57.5), (7.5, 1.5, 42), (8, 2, 54),
    (8.1, 2.5, 59), (8.1, 4.5, 59), (8.4, 3, 58), (8.4, 22, 67.5), (9, 0.5, 28), (9, 1.5, 36),
    (9, 2.5, 94), (9, 0, 18.5), (9.1, 1, 32), (9.2, 19, 77), (9.2, 17, 76), (9.2, 13.5, 75),
    (9.2, 7.5, 60), (9.2, 10, 66), (9.2, 11.5, 67), (9.2, 13, 74), (9.2, 11.5, 72),
    (9.5, 22, 70.5), (9.5, 2.7, 68), (10, 0, 20), (10, 1.5, 113), (10, 1, 32),
    (3, 0, 17), (5.5, 0.5, 14), (4, 0.5, 8), (2.5, 0.5, 6), (1, 0.5, 6),
    (5.5, 2, 8), (4, 2, 6), (2.5, 2, 4), (1, 2, 3), (5.1, 2.5, 6), (3, 3, -2.5),
    (1.25, 3, -2.5), (5.1, 3, 0), (5.1, 4, -7), (2.5, 4, -2),
    (0, 25.95, 70), (0, 14, 23), (0, 0, 6), (5.1, 25.95, 70), (10.35, 25.95, 71),
    (10.35, 14, 80), (10.35, 0, 20), (5.9, 24.6, 81), (5.9, 22.9, 76),
    (7.6, 24.6, 81), (7.6, 22.9, 76)
])

# Extract X, Y, and Z coordinates
x = data[:, 0]
y = data[:, 1]
z = data[:, 2]

# Apply a Z-axis offset (in cm) to shift the terrain data
z_offset = -4 #-40 voor poort #-72 gemiddelde beschoeiing diepte #-26 hoogte tuinzand nu #meting was op -19 #tuin=-2 #alles gelijk aan weg = -18 #poort=-44 # Adjust this value to move the data along the Z-axis
z += z_offset

#krijg gemiddeld verschil met straat
# Zoekwaarde voor x en y
zoek_x = 6.1
zoek_y = 0

# Zoek in de lijst
z_waarde = next((z for x, y, z in data if x == zoek_x and y == zoek_y), None)

# Create a grid over the domain (from 0 to 10.35 for X, and 0 to 25.95 for Y)
xi = np.linspace(0, 10.35, 250)
yi = np.linspace(0, 25.95, 250)
X, Y = np.meshgrid(xi, yi)

# Perform linear interpolation to get Z values for the entire grid
Z = griddata((x, y), z, (X, Y), method='linear')

# Convert Z values from cm to meters and invert them
Z_inverted = -Z / 100

# Mask areas
if aoi == "all":
    # Mask areas for total garden #was 8.40
    mask1 = (X >= 0) & (X <= 6) & (Y >= 4.1) & (Y <= 13.9)
    mask2 = (X >= 0) & (X <= 2.5) & (Y >= 16.97) & (Y <= 20.57)
    Z_inverted[mask1 | mask2] = np.nan
elif aoi == "poort":
    # Mask poort
    mask1 = (X >= 0) & (X <= 8.85) & (Y >= 0) & (Y <= 20.12)
    mask2 = (X >= 1.85) & (X <= 8.85) & (Y >= 12) & (Y <= 24.02)
    mask3 = (X >= 6) & (X <= 9.10) & (Y >= 0) & (Y <= 9)
    Z_inverted[mask1 | mask2 | mask3] = np.nan
elif aoi == "tuin":
    masktuin_1 = (X >= 0) & (X <= 8.85) & (Y >= 0) & (Y <= 20.12)
    masktuin_2 = (X >= 1.85) & (X <= 8.85) & (Y >= 12) & (Y <= 24.02)
    masktuin_3 = (X >= 6) & (X <= 9.60) & (Y >= 0) & (Y <= 9)
    # Combine the two masks using logical OR
    tuin_mask = masktuin_1 | masktuin_2 | masktuin_3
    # Get the inverse of the combined mask
    inverse_mask = ~tuin_mask
    # Mask areas for huis/schuur
    mask1 = (X >= 0) & (X <= 6) & (Y >= 4.1) & (Y <= 13.9)
    mask2 = (X >= 0) & (X <= 2.5) & (Y >= 16.97) & (Y <= 20.57)
    Z_inverted[inverse_mask|mask1|mask2] = np.nan
elif aoi == "voor-tuin":
    masktuin_1 = (X >= 0) & (X <= 8.85) & (Y >= 0) & (Y <= 20.12)
    masktuin_2 = (X >= 1.85) & (X <= 8.85) & (Y >= 12) & (Y <= 24.02)
    masktuin_3 = (X >= 6) & (X <= 9.60) & (Y >= 0) & (Y <= 9)
    # Combine the two masks using logical OR
    tuin_mask = masktuin_1 | masktuin_2 | masktuin_3
    # Get the inverse of the combined mask
    inverse_mask = ~tuin_mask
    # Mask areas for huis/schuur
    mask1 = (X >= 0) & (X <= 6) & (Y >= 0) & (Y <= 13.9)
    mask2 = (X >= 0) & (X <= 2.5) & (Y >= 16.97) & (Y <= 20.57)
    Z_inverted[inverse_mask|mask1|mask2] = np.nan

# Volume calculation only for negative parts of the surface
Z_negative = np.where(Z_inverted < 0, Z_inverted, 0)
dx = np.diff(xi).mean()
dy = np.diff(yi).mean()
volume = np.nansum(Z_negative) * dx * dy
print(f"Volume between surface and Z = 0 plane: {volume:.2f} m³")

# Create the plot
fig = plt.figure(figsize=(20.7, 25.95), dpi=100)
gs = GridSpec(2, 3, figure=fig, height_ratios=[1, 1])

# Image plot with axes (leftmost column)
ax0 = fig.add_subplot(gs[:, 0])
ax0.imshow(image)

# Invert the Y-axis labels
yticks = np.linspace(0, image.shape[0], 6)  # Get evenly spaced Y ticks
ax0.set_yticks(yticks)
ax0.set_yticklabels(np.linspace(25.95, 0, 6).round(2))  # Reverse the labels
# Set the X-axis labels
xticks = np.linspace(0, image.shape[1], 6)
ax0.set_xticks(xticks)
ax0.set_xticklabels(np.linspace(0, 10.35, 6).round(2))
ax0.set_xlabel('X Coordinate (meters)')
ax0.set_ylabel('Y Coordinate (meters)')
ax0.set_title("Garden Picture with Axes")

# 2D contour plot (middle column)
ax1 = fig.add_subplot(gs[:, 1])
contour = ax1.contourf(X, Y, Z_inverted, levels=20, cmap='terrain')
ax1.scatter(x, y, color='black', marker='o')
#ax1.plot([8.85,8.85],np.linspace(0,25.95,2))
#ax1.plot([9.10,9.10],np.linspace(0,25.95,2))
ax1.set_xlabel('X Coordinate (meters)')
ax1.set_ylabel('Y Coordinate (meters)')
ax1.set_title('2D Contour Map of Garden Terrain')
cbar = fig.colorbar(contour, ax=ax1, label='Height (meters)')

# Add the depth values (in meters) near each data point
for xi, yi, zi in zip(x, y, z / 100):
        ax1.text(xi, yi, f'{zi:.2f}m', color='black', fontsize=8, ha='center', va='bottom')

# Add min and max values to the colorbar
cbar.ax.text(0.5, -0.05, f'Min: {np.nanmin(Z_inverted):.2f} m', ha='center', va='center', color='blue', transform=cbar.ax.transAxes)
cbar.ax.text(0.5, 1.05, f'Max: {np.nanmax(Z_inverted):.2f} m', ha='center', va='center', color='red', transform=cbar.ax.transAxes)

# First 3D surface plot (top right)
ax2 = fig.add_subplot(gs[0, 2], projection='3d')
ax2.plot_surface(X, Y, Z_inverted, cmap='terrain', edgecolor='none')
ax2.plot_surface(X, Y, np.zeros_like(Z_inverted), color='lightblue', alpha=0.5)
ax2.scatter(x, y, -z / 100, color='black', s=20)
ax2.set_xlabel('X Coordinate (meters)')
ax2.set_ylabel('Y Coordinate (meters)')
ax2.set_zlabel('Height (meters)')
ax2.set_title('3D Surface Plot (Top)')

# Second 3D surface plot (bottom right)
ax3 = fig.add_subplot(gs[1, 2], projection='3d')
ax3.plot_surface(X, Y, Z_inverted, cmap='terrain', edgecolor='none')
ax3.plot_surface(X, Y, np.zeros_like(Z_inverted), color='lightblue', alpha=0.5)

# Green points between Z = 0 and negative surface
steps = 8
for i in range(steps):
    Z_step = np.where(Z_negative != 0, Z_negative * (i / steps), np.nan)
    ax3.scatter(X[~np.isnan(Z_step)], Y[~np.isnan(Z_step)], Z_step[~np.isnan(Z_step)], color='green', alpha=0.3, s=1)

# Add volume text below the second 3D surface plot
volume_text = f"Volume: {volume:.2f} m³/kuub"
ax3.text2D(0.5, -0.2, volume_text, transform=ax3.transAxes, fontsize=12, ha='center', color='darkgreen')

ax3.set_xlabel('X Coordinate (meters)')
ax3.set_ylabel('Y Coordinate (meters)')
ax3.set_zlabel('Height (meters)')
ax3.set_title('3D Surface Plot with Green Volume Points')

# titel toevoegen
# gemiddeld verschil en titel
fig.suptitle(f'Gebied: {aoi} | Gemiddeld verschil door ophoging tov straat: {z_waarde/100} m (bij negatief getal ligt de straat hoger dan het perceel)', fontsize=16)

# Display the plots
plt.show()
