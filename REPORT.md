# Discrete-Event Simulation of a Production System

## 1. Scope of the Prototype

This project implements a discrete-event simulation of a single-machine production system using SimPy. The system models the processing of jobs arriving over time, including the impact of machine breakdowns and repair periods.

The goal of the prototype is to capture the essential dynamics of a production system, including:
- stochastic job arrivals
- job processing behavior
- machine failures and recovery
- queue formation and waiting times

The model is intentionally kept simple to focus on core system behavior while remaining extensible for future improvements such as integration with real-world systems and data sources.


## 2. Chosen Machine States

The machine operates in three implicit states:

### 1. IDLE
- The machine is idle when no jobs are available in the queue.
- The system checks for new jobs at each time step.

### 2. PROCESSING
- The machine processes a job step-by-step.
- Processing is modeled in discrete time units to allow interruption by breakdown events.

### 3. BROKEN
- The machine enters this state when a breakdown occurs during processing.
- No processing occurs during this period.
- After repair, the machine resumes processing the interrupted job.

### Justification

These three states were selected as the minimal representation required to capture both productive and non-productive behavior of the machine. The inclusion of the BROKEN state is essential to reflect real-world disruptions and their impact on system performance.


## 3. Evaluation Approach and Findings

### Simulation Setup

- Simulation time: 100 time units  
- Job interarrival time: Uniform distribution between 1 and 5 time units  
- Processing time: Uniform distribution between 2 and 6 time units  
- Breakdown probability: 0.1 per time step  
- Repair time: Uniform distribution between 3 and 6 time units  

### Justification of Parameters

- Simulation Time (100 units):  
  Chosen to ensure that enough events (arrivals, breakdowns, repairs) occur to observe system behavior. Shorter simulations may not capture sufficient variability, while significantly longer simulations would not provide additional insights for this prototype.

- Interarrival Time (1–5):  
  A uniform distribution is used to represent variability in job arrivals without assuming any specific pattern. This keeps the model simple while still introducing randomness.

- Processing Time (2–6):  
  Reflects variability in job complexity. The range ensures that jobs take multiple time steps, allowing breakdowns to realistically interrupt processing.

- Breakdown Probability (0.1 per step):  
  A per-step probability is used instead of a fixed failure time to allow breakdowns to occur dynamically during processing. The value 0.1 was chosen to ensure that breakdowns occur frequently enough to observe their impact within the simulation duration.

- Repair Time (3–6):  
  A uniform distribution models variability in repair duration. This captures uncertainty while keeping the model simple.


### Findings

- Machine breakdowns significantly increase total processing time.
- Jobs continue to arrive during breakdown periods, leading to queue buildup.
- This results in increased waiting times and reduced machine utilization efficiency.
- The system demonstrates how disruptions propagate through the production flow.

System Boundary Assumption (Open System)

The system is modeled as an open system where job arrivals occur independently of the machine state. As a result, incoming jobs continue to arrive even during machine breakdowns, leading to queue accumulation.

This assumption reflects realistic production environments where demand is not halted due to machine failures. Instead, disruptions in processing lead to increased backlog and waiting times, which is an important effect captured by the simulation.



## 4. Possible Extension via External Interfaces (MQTT)

The simulation can be extended to interact with external systems using MQTT.

### Example Integration

- Publish machine state changes (IDLE, PROCESSING, BROKEN) to an MQTT broker
- Subscribe to real-time job arrival data
- Send simulation outputs to dashboards for monitoring

### Benefit

This would enable the simulation to act as a digital twin component, synchronizing with real-world production systems.



## 5. Approaches for Deriving Simulation Parameters from Log Data

To align the simulation with real-world systems, parameters can be estimated using historical log data.

### Possible Methods

- Interarrival Time Estimation:  
 Extract timestamps of job arrivals and compute time differences.

- Processing Time Estimation:  
  Measure time between job start and completion events.

- Failure Modeling (System Identification):  
  Estimate failure rates based on observed breakdown frequency.

- Repair Time Estimation:  
  Measure duration between failure and recovery events.

These methods fall under system identification, where model parameters are inferred from observed system behavior.


## 6. Required Real-World Log Data

To maintain alignment with reality, the following data would be required:

- Job arrival timestamps  
- Job processing start and finish times  
- Machine state logs (idle, processing, breakdown)  
- Breakdown occurrence timestamps  
- Repair start and end times  

### Justification

These data points allow estimation of all key simulation parameters and enable continuous calibration of the model.


## 7. Assumptions and Limitations

### Assumptions

- The system consists of a single machine  
- Jobs are processed in a FIFO (first-in-first-out) manner  
- Job arrivals are independent of machine state  
- Breakdown probability is constant over time  
- Repair times are independent of failure cause  

### Limitations

- The discrete-time approximation simplifies real-world continuous behavior  
- Breakdown probability is assumed rather than derived from real data  
- No prioritization or job types are considered  
- External system integration is not implemented, only conceptualized  
