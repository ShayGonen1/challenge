"""
Radial Force Problem
====================
A point mass m moves under a radial force: F = -F0 * r_hat
where r_hat is the unit vector in the direction of the position vector.

Initial position: R * x_hat   (on the positive x-axis)
"""

import numpy as np
import matplotlib.pyplot as plt


def get_common_inputs():
    m  = float(input("Enter mass m (kg): "))
    F0 = float(input("Enter force magnitude F0 (N): "))
    R  = float(input("Enter initial distance R (m): "))
    return m, F0, R


# ---------------------------------------------------------------------------
# Section 1 – released from rest; when does it first stop?
# ---------------------------------------------------------------------------
def section1(m, F0, R):
    """
    1-D motion along x-axis.
    Phase 1 (x > 0): a = -F0/m  →  x(t) = R - ½(F0/m)t²
    Phase 2 (x < 0): a = +F0/m  →  symmetric, so body stops at x = -R.

    Time to first stop = 2 * sqrt(2mR / F0)
    """
    t_stop = 2.0 * np.sqrt(2.0 * m * R / F0)

    print(f"\n--- Section 1 ---")
    print(f"Body released from rest at position ({R}, 0) m")
    print(f"First stop at t = 2√(2mR/F₀) = {t_stop:.6f} s")
    print(f"Position at stop: x = -R = {-R} m")
    return t_stop


# ---------------------------------------------------------------------------
# Section 2 – constant distance from origin (circular orbit)
# ---------------------------------------------------------------------------
def section2(m, F0, R):
    """
    For circular orbit: centripetal acceleration = v²/R = F0/m
    => v = sqrt(F0 * R / m)
    Direction: ŷ (perpendicular to x̂, consistent with right-hand convention)
    """
    v_circ = np.sqrt(F0 * R / m)

    print(f"\n--- Section 2 ---")
    print(f"For constant distance R = {R} m from origin:")
    print(f"Required initial speed = √(F₀R/m) = {v_circ:.6f} m/s")
    print(f"Direction: ŷ  (i.e., v₀ = {v_circ:.4f} ŷ m/s)")
    return v_circ


# ---------------------------------------------------------------------------
# Section 3 – time difference between the two motions reaching -R·x̂
# ---------------------------------------------------------------------------
def section3(m, F0, R):
    """
    Section-1 motion (1-D): reaches -R at t₁ = 2√(2mR/F₀)
    Section-2 motion (circular): half-period = π/ω = π√(mR/F₀)
    |Δt| = √(mR/F₀) * |2√2 - π|
    """
    t1 = 2.0 * np.sqrt(2.0 * m * R / F0)          # from section 1
    omega = np.sqrt(F0 / (m * R))
    t2 = np.pi / omega                              # half-period of circular orbit
    delta_t = abs(t1 - t2)

    print(f"\n--- Section 3 ---")
    print(f"Section-1 time to reach -R·x̂: t₁ = 2√(2mR/F₀) = {t1:.6f} s")
    print(f"Section-2 time to reach -R·x̂: t₂ = π√(mR/F₀)  = {t2:.6f} s")
    print(f"|Δt| = √(mR/F₀)·|2√2 - π| = {delta_t:.6f} s")
    return delta_t


# ---------------------------------------------------------------------------
# Section 4 – Euler-method simulation
# ---------------------------------------------------------------------------
def euler_method(m, F0, R, v0_y, T, N=10000):
    """
    Equation of motion:  m * r'' = -F0 * r_hat  =>  r'' = -(F0/m) * r / |r|

    Euler update:
        v_{n+1} = v_n + a_n * dt
        r_{n+1} = r_n + v_n * dt
    """
    dt = T / N
    pos = np.array([float(R),   0.0])
    vel = np.array([0.0,        float(v0_y)])

    positions = np.empty((N + 1, 2))
    times     = np.empty(N + 1)
    positions[0] = pos
    times[0]     = 0.0

    for i in range(N):
        r_mag = np.linalg.norm(pos)
        if r_mag == 0.0:
            acc = np.zeros(2)
        else:
            acc = -(F0 / m) * pos / r_mag          # a = -F0/m * r_hat

        pos = pos + vel * dt
        vel = vel + acc * dt

        positions[i + 1] = pos
        times[i + 1]     = (i + 1) * dt

    return times, positions


def section4(m, F0, R, T):
    """
    Initial velocity: 3√(F₀R/m) ŷ
    Solve equations of motion with Euler method (N=10000 steps over [0, T]).
    Print |r| at t=T, then plot the trajectory.
    """
    v0_y = 3.0 * np.sqrt(F0 * R / m)

    print(f"\n--- Section 4 ---")
    print(f"Initial position : ({R}, 0) m")
    print(f"Initial velocity : (0, {v0_y:.6f}) m/s  = 3√(F₀R/m) ŷ")
    print(f"Simulation period: T = {T} s  (N = 10000 steps, dt = {T/10000:.4f} s)")

    times, positions = euler_method(m, F0, R, v0_y, T, N=10000)

    final_r = np.linalg.norm(positions[-1])
    print(f"\nDistance from origin at t = {T} s: |r| = {final_r:.6f} m")

    # ---- plot ---------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 9))
    ax.plot(positions[:, 0], positions[:, 1],
            color='royalblue', linewidth=0.6, alpha=0.8, label='Trajectory')
    ax.plot(*positions[0],  'go', ms=9, zorder=5, label='Start  t=0')
    ax.plot(*positions[-1], 'rs', ms=9, zorder=5, label=f'End  t={T} s')
    ax.plot(0, 0, 'k+', ms=14, mew=2.5, zorder=5, label='Origin')

    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(R * np.cos(theta), R * np.sin(theta),
            'gray', ls='--', lw=1, alpha=0.6, label=f'Circle r={R} m')

    ax.set_xlabel('x  (m)', fontsize=12)
    ax.set_ylabel('y  (m)', fontsize=12)
    ax.set_title(
        r'Trajectory under $\vec{F}=-F_0\hat{r}$, '
        r'$v_0=3\sqrt{F_0 R/m}\,\hat{y}$'
        f'\nm={m} kg,  F₀={F0} N,  R={R} m,  T={T} s',
        fontsize=12
    )
    ax.legend(fontsize=10)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('trajectory.png', dpi=150)
    print("Trajectory plot saved to  trajectory.png")
    plt.show()

    return final_r, positions


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 55)
    print("  Point mass under constant-magnitude radial force")
    print("  F = -F₀ r̂    (always directed toward the origin)")
    print("  Initial position: R x̂")
    print("=" * 55)

    section = int(input("\nEnter section number (1 / 2 / 3 / 4): "))
    m, F0, R = get_common_inputs()

    if section == 1:
        section1(m, F0, R)

    elif section == 2:
        section2(m, F0, R)

    elif section == 3:
        section3(m, F0, R)

    elif section == 4:
        T = float(input("Enter simulation time T (s): "))
        section4(m, F0, R, T)

    else:
        print("Invalid section number. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
