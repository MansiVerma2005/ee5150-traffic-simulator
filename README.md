# EE5150 - Traffic Simulator

A modular traffic simulation system for a network of directional roads and junctions.  
This project models vehicle movement, routing, congestion, and queueing behavior in a multi-junction road network.

---

## 📌 Features

- Multi-junction road network (2-way, 3-way, 4-way support)
- Directional roads with capacity constraints
- Vehicles with source and destination
- Routing using BFS (path-based movement)
- Time-step simulation engine
- Queueing and congestion modeling
- Animated visualization (GIF output)
- Basic statistics (vehicle count, waiting time)

---

## 🗂️ Project Structure
traffic-simulator/

- ├── main.py # Defines network & runs simulation
- ├── traffic.gif # Output animation
- ├── README.md
- ├── requirements.txt
- └── traffic_sim/
  [init.py,
 road.py # Road model with capacity & travel time,
 junction.py # Junction logic & scheduling,
 vehicle.py # Vehicle + routing logic,
 source.py # Traffic generation,
 routing.py # BFS path finding,
 simulation.py # Core simulation engine,
 visualization.py # Frame rendering & animation]


---
## Network Description

The simulation uses a multi-path network with:

Splitting junctions (traffic divergence)
Merging junctions (traffic competition)
Multiple routes between source and destination

This allows observation of:

- Traffic flow distribution
- Congestion buildup
- Queue dynamics

## Simulation Details
### Vehicle Behavior
Each vehicle is assigned a source and destination
A path is computed using BFS
Vehicles move step-by-step along roads
Vehicles are removed upon reaching destination
### Road Model
Each road has:
Capacity (max vehicles)
Travel time (delay)
Vehicles form queues on roads
### Junction Logic
Vehicles from incoming roads compete to move forward
Movement depends on:
- Road availability
- Capacity constraints
- Traffic Generation

Vehicles are generated using a probabilistic source (rate-based)
Destinations are randomly assigned

## 📊 Statistics Collected
Total vehicles generated
Average waiting time
Simulation time steps

## 🔧 Design Choices
Time-step simulation (simple and efficient)
BFS-based routing for simplicity
Queue-based road model for congestion realism
Modular architecture (easy to extend)

## 🚀 Possible Improvements
- Traffic light scheduling at junctions
- Shortest path routing (Dijkstra)
- Real-time congestion graphs
- Dynamic rerouting based on traffic
- Interactive visualization

## 🎯 Key Learnings
Modeling discrete event systems
Graph-based routing algorithms
Queueing and congestion dynamics
Modular software design

The project was taken up as an assignment as a part of the course EE5150: Communication Networks offered by the Department of Electrical Engineering, IIT Madras by Professor Ventakesh R.

# 👩‍💻 Author

Mansi Verma
EE23B186
Department of Electricla Engineering, IIT Madras

