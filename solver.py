"""Laminar-Transitional-Turbulent Solver"""
from numpy import log as ln
from numpy import exp, clip, asarray, zeros_like, full_like, log10, sqrt, max, abs

def solve_turbulent(Re, K, tolerance=1e-6, limit=50) -> float:
    '''Under turbulent flow, computes friction factor for given Reynolds number and relative pipe roughness
    
    Parameters:
    Re (float): Reynolds Number
    K (float): Relative Pipe Roughness (epsilon/D)

    Constraints:
    Output only reliable for Re > 4000.

    Returns:
    Friction factor (float)

    Uses iterative method
    '''
    f = full_like(Re, 0.02, dtype=float)
    for i in range(limit):
        f_new = (-2.0 * log10(K/3.7 + 2.51/(Re*sqrt(f))))**-2
        if max(abs(f_new - f)) < tolerance:
            break
        f = f_new
    return f

def solve_laminar(Re, *args) -> float:
    '''Under laminar flow, computes friction factor for given Reynolds number
    
    Parameters:
    Re (float): Reynolds Number

    Constraints:
    Output only reliable for Re < 2300.

    Returns:
    Friction factor (float)
    '''
    f = 64/Re
    return f

def smoothstep(x):
    return 3*x**2 - 2*x**3

def solve_transitional(Re, K) -> float:
    '''Under transitional flow, computes friction factor for given Reynolds number and relative pipe roughness
    
    Parameters:
    Re (float): Reynolds Number
    K (float): Relative Pipe Roughness (epsilon/D)

    Constraints:
    Output only reliable for 2300 < Re < 4000.

    Returns:
    Friction factor (float)

    Uses weighted mean between laminar and turbulent solve outputs.
    '''
    f_laminar = solve_laminar(Re)
    f_turbulent = solve_turbulent(Re,K)
    blending_parameter = (Re - 2300)/1700
    smoothed_parameter = smoothstep(clip(blending_parameter, 0.0, 1.0))
    f = exp((1 - smoothed_parameter) * ln(f_laminar) + smoothed_parameter * ln(f_turbulent))
    return f

def friction_factor(Re, K):
    '''Calculates friction factor across a space of Re and K values
    Uses a mix of the laminar model, Colebrook-White turbulent model, and an interpolated transitional model
    
    Parameters:
    Re (np.meshgrid): Reynolds Number
    K (np.meshgrid): Relative Pipe Roughness (epsilon/D)

    Returns:
    Friction factor (np array)
    '''
    Re = asarray(Re)
    f = zeros_like(Re, dtype=float)

    laminar = Re <= 2300
    transitional = (Re > 2300) & (Re < 4000)
    turbulent = Re >= 4000

    f[laminar] = solve_laminar(Re[laminar])
    f[transitional] = solve_transitional(Re[transitional], K[transitional])
    f[turbulent] = solve_turbulent(Re[turbulent], K[turbulent])

    return f

def friction_factor_colebrook_only(Re, K):
    '''Calculates friction factor across a space of Re and K values
    Uses only the Colebrook-White turbulent model across the whole space
    
    Parameters:
    Re (np.meshgrid): Reynolds Number
    K (np.meshgrid): Relative Pipe Roughness (epsilon/D)

    Returns:
    Friction factor (np array)
    '''
    Re = asarray(Re)
    f = zeros_like(Re, dtype=float)

    turbulent = True

    f[turbulent] = solve_turbulent(Re[turbulent], K[turbulent])

    return f