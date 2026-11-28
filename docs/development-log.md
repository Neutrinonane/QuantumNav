# QuantumNav Development Log

This document records the development and learning process behind
QuantumNav.

---

## Day 0 — Project Initialization

**Date:** 11 August 2026

### Objective

Begin development of QuantumNav as a long-term project exploring
spacecraft navigation, simulation, sensing, and eventually
quantum-sensing-inspired navigation.

### Why I am building this

I am interested in the intersection of:

- Aerospace
- Quantum physics
- Simulation
- AI
- Software engineering

Rather than attempting to build the complete system immediately,
QuantumNav will be developed incrementally.

### Initial Architecture

Orbital Dynamics
→ True Spacecraft State
→ Sensor Measurements
→ Navigation Estimation
→ Navigation Error
→ Mission Analysis

### Current Technology

Python → NumPy → Matplotlib → Git/GitHub

### First Milestone

Build a basic Earth-orbit simulation capable of producing a
physically sensible spacecraft trajectory.

### Deliberately Out of Scope for Now

- AI
- Quantum sensor models
- React
- Three.js
- Web interface
- Mars missions
- Complex mission optimization

### Next Step

Learn the minimum Python and orbital-mechanics concepts required
to implement the first orbital simulation.

## Milestone 2 — Minimum Python Fundamentals

### Objective

Learn the minimum Python concepts required to begin building
QuantumNav rather than trying to learn the entire language first.

### Topics covered

- Variables and basic data types
- Numbers and mathematical operations
- Strings and booleans
- Lists
- Dictionaries
- Conditional statements
- `for` and `while` loops
- Functions
- Imports and modules
- NumPy arrays
- Basic debugging and reading error messages

### Why this matters for QuantumNav

Python will be the primary programming language for the initial
simulation. NumPy will later be used to represent spacecraft
position, velocity, acceleration, and other numerical quantities.

### Result

I can now write and run basic Python programs and use NumPy
arrays for numerical calculations.

### Next

Learn the orbital-mechanics concepts required to construct the
spacecraft's initial orbital state.

## Milestone 3 — Orbital Mechanics Fundamentals

### Objective

Understand the basic orbital-mechanics concepts required to
construct a physically sensible initial spacecraft state.

### Concepts learned

- Earth radius
- Altitude vs. distance from Earth's center
- Earth's standard gravitational parameter, μ
- Circular orbital velocity
- Orbital period
- Position vectors
- Velocity vectors
- The relationship between position and velocity in a circular orbit

### Important equations

Circular orbital velocity:

v = √(μ / r)

Orbital period:

T = 2π√(r³ / μ)

### Initial simulation conditions

The first QuantumNav scenario uses:

- Earth
- 400 km spacecraft altitude
- Circular orbit
- Three-dimensional position and velocity vectors

### Result

The required equations and physical quantities are understood
well enough to calculate the spacecraft's initial position,
velocity, and orbital period.

### Next

Implement the calculated orbital state in Python.

## Milestone 4 — Initial 3D Orbital State

### Objective

Create the initial state of a spacecraft in a 400 km circular Earth orbit.

### What I implemented

- Earth radius
- Earth's standard gravitational parameter
- Orbital radius calculation
- Circular orbital velocity calculation
- 3D spacecraft position vector
- 3D spacecraft velocity vector
- Orbital period calculation

### Results

- Altitude: 400 km
- Orbital radius: approximately 6771 km
- Orbital velocity: approximately 7.67 km/s
- Orbital period: approximately 92.4 minutes

### What I learned

[Write 2–4 things in your own words.]

### Current limitation

The spacecraft is currently represented only by its initial
position and velocity. Its trajectory is not being propagated
through time yet.

### Next

Implement numerical propagation so that the spacecraft's position
and velocity change with time under Earth's gravitational acceleration.