import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def pendulum_rhs(t, X, g=9.81, L=1.0, m=1.0, c=0.5):
    x, xp = X
    dx = xp
    dxp = -(c/(m*L*L))*xp - (g/L)*np.sin(x)
    return [dx, dxp]

if __name__ == "__main__":
    X0 = [np.deg2rad(30), 0.0]  # initial x and x'
    t_eval = np.linspace(0, 10, 2001)
    sol = solve_ivp(pendulum_rhs, (0, 10), X0, t_eval=t_eval)

    plt.plot(sol.t, sol.y[0], label="x(t)")
    plt.plot(sol.t, sol.y[1], label="x'(t)")
    plt.legend()
    plt.show()
