import matplotlib.pyplot as plt

# Clear labels explain what each axis represents and include units.
time = [0, 1, 2, 3, 4]
distance = [0, 5, 11, 18, 24]
plt.plot(time, distance)
plt.xlabel("Time (seconds)")
plt.ylabel("Distance (metres)")
plt.title("Distance over Time")
plt.show()
