# Ray Riders !!

**Chosen Extension:** Ray Riders (Week 5 Challenge — Task Fault Tolerance in Ray vs. MPI)

## Overview
Long distributed simulations can fail if a node goes down mid-run. This project ports a $\pi$ estimator to Ray tasks using `ObjectRef` and automatic task retries, compares it against an MPI baseline under node failure, and measures the resulting accuracy, overhead time, and abort behavior.
_
## Repository Structure
- `baseline/pi_serial.py`: Serial baseline $\pi$ estimator and execution timer.
- `ray_version/pi_ray.py`: Distributed $\pi$ estimator using Ray tasks, `ObjectRef`, and fault tolerance.
- `mpi_version/pi_mpi.py`: MPI $\pi$ estimator used to demonstrate failure/abort behavior when a node stops.
