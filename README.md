# 3D Moody Diagram

A 3D-plotted version of the Moody diagrams used to determine the friction factor in the Darcy-Weisbach equation.
Computes and plots the friction factor values across variable Reynold number (Re) and pipe surface roughness (K) values.

Uses the linear, Re-dependent model for laminar flow, the Colebrook-White equation for turbulent flow, and a logarithmic interpolation for transitional flow.
Colebrook-White solved iteratively with tolerance 10^-6.

![alt text](https://github.com/Jawad12256/3D-Moody-Diagram/blob/main/plotted_graphs.jpg "Plotted Graphs")

To generate the graphs, run plotter.py
