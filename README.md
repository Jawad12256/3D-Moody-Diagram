# 3D Moody Diagram

A 3D-plotted version of the Moody diagrams used to determine the friction factor in the Darcy-Weisbach equation.
Computes and plots the friction factor values across variable Reynold number (Re) and pipe surface roughness (K) values.

Uses the linear, Re-dependent model for laminar flow, the Colebrook-White equation for turbulent flow, and a logarithmic interpolation for transitional flow.
Colebrook-White solved iteratively with tolerance 10^-6.

To generate the graphs, run plotter.py
