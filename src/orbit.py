import numpy as np

EARTH_RADIUS_KM = 6371.0
EARTH_MU_KM3_S2 = 398600.4418
ALTITUDE_KM = 400.0
orbital_radius_km = EARTH_RADIUS_KM + ALTITUDE_KM
reference_orbit_radius_km = orbital_radius_km
orbital_velocity_km_s = np.sqrt(
    EARTH_MU_KM3_S2/orbital_radius_km
)
orbital_period_s = 2 * np.pi * np.sqrt(
    orbital_radius_km**3 / EARTH_MU_KM3_S2
)

    
position_km = np.array([
    orbital_radius_km,
    0.0,
    0.0
    
]) 
velocity_km_s = np.array([
    0.0,
    orbital_velocity_km_s,
    0.0
])
orbital_period_s = 2 * np.pi * np.sqrt(
    orbital_radius_km**3 / EARTH_MU_KM3_S2
)
def calculate_gravitational_acceleration(position):
    distance = np.linalg.norm(position)

    acceleration = (
        -EARTH_MU_KM3_S2 * position / distance**3
    )

    return acceleration

def rk4_step(position, velocity, dt):

    # k1
    k1_position = velocity
    k1_velocity = calculate_gravitational_acceleration(position)

    # k2
    k2_position = velocity + 0.5 * dt * k1_velocity
    k2_velocity = calculate_gravitational_acceleration(
        position + 0.5 * dt * k1_position
    )

    # k3
    k3_position = velocity + 0.5 * dt * k2_velocity
    k3_velocity = calculate_gravitational_acceleration(
        position + 0.5 * dt * k2_position
    )

    # k4
    k4_position = velocity + dt * k3_velocity
    k4_velocity = calculate_gravitational_acceleration(
        position + dt * k3_position
    )

    new_position = position + (dt / 6) * (
        k1_position + 2*k2_position + 2*k3_position + k4_position
    )

    new_velocity = velocity + (dt / 6) * (
        k1_velocity + 2*k2_velocity + 2*k3_velocity + k4_velocity
    )

    return new_position, new_velocity

acceleration_km_s2 = calculate_gravitational_acceleration(
    position_km
)

dt = 1.0  
simulation_time = 3600  

steps = int(simulation_time / dt)


current_position_km = position_km.copy()
current_velocity_km_s = velocity_km_s.copy()
x_positions = []
y_positions = []

for step in range(steps):

    current_position_km, current_velocity_km_s = rk4_step(
        current_position_km,
        current_velocity_km_s,
        dt
    )

    x_positions.append(current_position_km[0])
    y_positions.append(current_position_km[1])

    

final_radius_km = np.linalg.norm(current_position_km)
radius_error_km = (
    final_radius_km - reference_orbit_radius_km
)
final_altitude_km = final_radius_km - EARTH_RADIUS_KM

print("Earth radius:", EARTH_RADIUS_KM, "km")
print("Altitude:", ALTITUDE_KM, "km")
print("Orbital Radius", orbital_radius_km, "km")
print("Orbital Velocity", orbital_velocity_km_s, "km/s")
print("Orbital Period", orbital_period_s, "s")
print("Position:", position_km, "km")
print("Velocity:", velocity_km_s, "km/s")
print("Gravitational acceleration:", acceleration_km_s2, "km/s²")
print("\n=== After 60 Minutes ===")
print("Final position:", current_position_km, "km")
print("Final velocity:", current_velocity_km_s, "km/s")
print("Final orbital radius:", final_radius_km, "km")
print("Final altitude:", final_altitude_km, "km")
print("\nRadius error:", radius_error_km, "km")

import matplotlib.pyplot as plt
earth = plt.Circle(
    (0, 0),
    EARTH_RADIUS_KM,
    color="blue",
    alpha=0.3
)

fig, ax = plt.subplots()

ax.add_patch(earth)

ax.plot(
    x_positions,
    y_positions,
    label="Spacecraft Orbit"
)

ax.scatter(
    x_positions[0],
    y_positions[0],
    color="green",
    label="Start"
)

ax.scatter(
    x_positions[-1],
    y_positions[-1],
    color="red",
    label="End"
)

ax.set_xlabel("X Position (km)")
ax.set_ylabel("Y Position (km)")
ax.set_title("QuantumNav - Spacecraft Orbit")

ax.set_aspect("equal", adjustable="box")
ax.grid(True)
ax.legend()

plt.show()


