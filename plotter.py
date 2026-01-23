"""Plotter"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
from mpl_toolkits.mplot3d import Axes3D
from solver import friction_factor, friction_factor_colebrook_only

Re = np.logspace(2.5, 8, 200)
K = np.logspace(-6, -0.5, 200)

Re_grid, K_grid = np.meshgrid(Re, K)
f_interp = friction_factor(Re_grid, K_grid)
f_colebrook = friction_factor_colebrook_only(Re_grid, K_grid)

rcParams['axes3d.mouserotationstyle'] = 'azel'

fig = plt.figure(figsize=(12, 7))
ax1 = fig.add_subplot(121, projection='3d')
ax2 = fig.add_subplot(122, projection='3d')

ax1.plot_surface(
    np.log10(Re_grid),
    np.log10(K_grid),
    f_interp,
    cmap="inferno",
    linewidth=0,
    antialiased=True
)
ax1.set_title("Interpolated friction factor")
ax1.set_xlabel("log10(Re)")
ax1.set_ylabel("log10(K)")
ax1.set_zlabel("f")

ax2.plot_surface(
    np.log10(Re_grid),
    np.log10(K_grid),
    f_colebrook,
    cmap="inferno",
    linewidth=0,
    antialiased=True
)
ax2.set_title("Colebrook-only friction factor")
ax2.set_xlabel("log10(Re)")
ax2.set_ylabel("log10(K)")
ax2.set_zlabel("f")

def link_3d_axes(ax_source, ax_target, fig):
    def on_move(event):
        if event.inaxes == ax_source:
            ax_target.view_init(
                elev=ax_source.elev,
                azim=ax_source.azim
            )
            fig.canvas.draw_idle()

    fig.canvas.mpl_connect('motion_notify_event', on_move)

link_3d_axes(ax1, ax2, fig)
link_3d_axes(ax2, ax1, fig)
ax2.set_zlim(ax1.get_zlim())

plt.tight_layout()
plt.show()