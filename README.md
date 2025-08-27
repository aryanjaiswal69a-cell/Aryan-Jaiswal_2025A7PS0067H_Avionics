The file has pressure readings, but also some junk values (*****, headers, spaces).
So, instead of directly loading everything, the code filters out only valid numeric values.
We use the barometric formula to convert atmospheric pressure into altitude (height above ground).
This step is essential because pressure decreases with height, so altitude can be derived from pressure data.
Real-world sensors fluctuate. If we directly plot the raw data, the graph will look messy.
To make the results more realistic, we apply a moving average filter that smooths out random variations.
Once we know the altitude at each second, velocity can be found by taking the change in altitude over time (derivative).
Since the data is sampled every second, we create a time array (0, 1, 2, …).
Two plots:
Altitude vs Time (blue line)
Velocity vs Time (red line)
Instead of showing a static graph, the code uses matplotlib.animation.FuncAnimation to reveal one point at a time.
This makes the graph look like it’s “growing” in real-time, which is more engaging.
