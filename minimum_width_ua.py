import matplotlib.pyplot as plt
import numpy as np

# Urban Arrow dimensions (in meters)
arrow_length = 2.5  # Length of the vehicle (e.g., bike + cargo box)
arrow_width = 0.9   # Width of the vehicle

def plot_urban_arrow_turn(length, width):
    """
    Plots the urban arrow (as a rectangle) making a 90-degree turn and calculates the minimum gateway width.
    """
    # Define the corner points of the rectangle (urban arrow)
    rectangle = np.array([
        [0, 0],
        [length, 0],
        [length, width],
        [0, width],
        [0, 0]  # Close the rectangle
    ])

    # Plot the initial position
    plt.plot(rectangle[:, 0], rectangle[:, 1], label="Start Position", color="blue")

    # Rotate the rectangle 90 degrees around the bottom-left corner
    rotation_matrix = np.array([[0, -1], [1, 0]])
    rotated_rectangle = np.dot(rectangle - [0, 0], rotation_matrix) + [0, width]

    # Plot the rotated position
    plt.plot(rotated_rectangle[:, 0], rotated_rectangle[:, 1], label="90° Turn", color="red")

    # Calculate the minimum gateway width required
    min_gateway_width = length + width

    # Plot the gateway boundaries
    plt.axhline(y=0, color='black', linestyle='--')
    plt.axhline(y=min_gateway_width, color='black', linestyle='--', label=f"Min Gateway Width: {min_gateway_width:.2f} m")

    # Annotations and labels
    plt.title("Urban Arrow 90° Turn - Gateway Width Requirement")
    plt.xlabel("Distance (m)")
    plt.ylabel("Width (m)")
    plt.legend()
    plt.grid(True)
    plt.axis("equal")

    # Show the plot
    plt.show()

# Run the function to plot the urban arrow turn
plot_urban_arrow_turn(arrow_length, arrow_width)

