import matplotlib
matplotlib.use('MacOSX')  # Ensure using the macOS backend
import matplotlib.pyplot as plt
import numpy as np

# Generate some data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Create the plot
plt.plot(x, y)
plt.title('Sine wave')
plt.xlabel('x')
plt.ylabel('sin(x)')

# Display the plot
plt.show()
