"""
תמונות השמיים לפי תלמי ולפי קופרניקוס
Geocentric (Ptolemy) vs. Heliocentric (Copernicus) solar-system model.

Bodies:
  Earth (ארץ)  : R_E = 1.00 AU,  T_E = 1.00 year
  Mars  (מאדים): R_M = 1.52 AU,  T_M = 1.88 years

At t = 0 all bodies lie on the positive x-axis.

Controls:
  Checkboxes – toggle visibility of Sun (חמה), Earth (ארץ), Mars (מאדים)
  Slider     – manually set time (0 – 10 years)
  Play/Pause button
"""

import numpy as np
import matplotlib
# Try interactive backends in order of preference
for _backend in ("TkAgg", "Qt5Agg", "Qt6Agg", "WXAgg", "macosx"):
    try:
        matplotlib.use(_backend)
        import matplotlib.pyplot as plt
        plt.figure()          # test that it actually opens
        plt.close()
        break
    except Exception:
        continue
else:
    import matplotlib.pyplot as plt   # fall back to whatever default works
import matplotlib.animation as animation
from matplotlib.widgets import CheckButtons, Slider, Button

# ---------------------------------------------------------------------------
# Orbital parameters
# ---------------------------------------------------------------------------
R_EARTH = 1.00   # AU
R_MARS  = 1.52   # AU
T_EARTH = 1.00   # years
T_MARS  = 1.88   # years
T_MAX   = 10.0   # years (slider range)
DT      = 0.01   # years per animation frame

# Number of trail points kept for each body
TRAIL_LEN = 300

# ---------------------------------------------------------------------------
# Position functions
# ---------------------------------------------------------------------------

def helio_positions(t):
    """Return Sun, Earth, Mars positions in the heliocentric frame."""
    sun = np.array([0.0, 0.0])

    theta_e = 2 * np.pi * t / T_EARTH
    earth = np.array([R_EARTH * np.cos(theta_e),
                      R_EARTH * np.sin(theta_e)])

    theta_m = 2 * np.pi * t / T_MARS
    mars = np.array([R_MARS * np.cos(theta_m),
                     R_MARS * np.sin(theta_m)])

    return sun, earth, mars


def geo_positions(t):
    """Return Sun, Earth (fixed at origin), Mars positions in geocentric frame.

    In the geocentric (Ptolemaic) frame the Earth is always at the origin.
    Every other body's position = heliocentric position − Earth's heliocentric position.

    For Mars this yields the classic *epicycle* motion:
        r_mars_geo = r_mars_helio − r_earth_helio
                   = (r_mars_helio − r_sun) + (r_sun − r_earth_helio)
                   = r_mars_on_deferent  +  r_on_epicycle   (Ptolemaic language)
    """
    sun_h, earth_h, mars_h = helio_positions(t)

    earth_geo = np.array([0.0, 0.0])
    sun_geo   = sun_h  - earth_h      # = -earth_h  (Sun revolves around Earth)
    mars_geo  = mars_h - earth_h      # Mars traces an epicycle

    return sun_geo, earth_geo, mars_geo


# ---------------------------------------------------------------------------
# Build figure and axes
# ---------------------------------------------------------------------------
fig = plt.figure(figsize=(14, 8))
fig.patch.set_facecolor('#0d0d1a')

# Two main axes: left = Ptolemy, right = Copernicus
ax_ptol = fig.add_axes([0.04, 0.22, 0.42, 0.73])
ax_cop  = fig.add_axes([0.54, 0.22, 0.42, 0.73])

for ax in (ax_ptol, ax_cop):
    ax.set_facecolor('#0d0d1a')
    ax.set_aspect('equal')
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.tick_params(colors='#888888')
    for spine in ax.spines.values():
        spine.set_edgecolor('#333355')
    ax.grid(True, color='#1a1a2e', linewidth=0.8, zorder=0)

ax_ptol.set_title('מודל תלמי (גיאוצנטרי)', color='white', fontsize=13, pad=6)
ax_cop .set_title('מודל קופרניקוס (הליוצנטרי)', color='white', fontsize=13, pad=6)
ax_ptol.set_xlabel('x  (AU)', color='#888888', fontsize=9)
ax_cop .set_xlabel('x  (AU)', color='#888888', fontsize=9)
ax_ptol.set_ylabel('y  (AU)', color='#888888', fontsize=9)

# Reference orbits (static dashed circles) --------------------------------
theta_ref = np.linspace(0, 2 * np.pi, 400)

# Copernicus: Earth orbit + Mars orbit around Sun
ax_cop.plot(R_EARTH * np.cos(theta_ref), R_EARTH * np.sin(theta_ref),
            color='#334455', lw=0.8, ls='--', zorder=1)
ax_cop.plot(R_MARS * np.cos(theta_ref), R_MARS * np.sin(theta_ref),
            color='#334455', lw=0.8, ls='--', zorder=1)

# Ptolemy: Sun's orbit around Earth (radius = 1 AU)
ax_ptol.plot(R_EARTH * np.cos(theta_ref), R_EARTH * np.sin(theta_ref),
             color='#334455', lw=0.8, ls='--', zorder=1)

# Body colours and sizes
BODY_STYLES = {
    'sun':   {'color': '#FFD700', 'ms': 14, 'label': 'חמה (שמש)'},
    'earth': {'color': '#4488FF', 'ms': 10, 'label': 'ארץ'},
    'mars':  {'color': '#FF5533', 'ms': 9,  'label': 'מאדים'},
}

# ---------------------------------------------------------------------------
# Artists: dots + trails
# ---------------------------------------------------------------------------
dots_ptol = {}
trails_ptol = {}
dots_cop  = {}
trails_cop  = {}

for key, style in BODY_STYLES.items():
    # Ptolemy axis
    trail_p, = ax_ptol.plot([], [], color=style['color'],
                             alpha=0.35, lw=1.0, zorder=2)
    dot_p,   = ax_ptol.plot([], [], 'o', color=style['color'],
                             ms=style['ms'], zorder=5,
                             markeredgecolor='white', markeredgewidth=0.5)
    dots_ptol[key]  = dot_p
    trails_ptol[key] = trail_p

    # Copernicus axis
    trail_c, = ax_cop.plot([], [], color=style['color'],
                            alpha=0.35, lw=1.0, zorder=2)
    dot_c,   = ax_cop.plot([], [], 'o', color=style['color'],
                            ms=style['ms'], zorder=5,
                            markeredgecolor='white', markeredgewidth=0.5)
    dots_cop[key]  = dot_c
    trails_cop[key] = trail_c

# Labels on Copernicus axis
ax_cop.plot([], [], 'o', color=BODY_STYLES['sun']['color'],
            ms=9, label='חמה (שמש)')
ax_cop.plot([], [], 'o', color=BODY_STYLES['earth']['color'],
            ms=7, label='ארץ')
ax_cop.plot([], [], 'o', color=BODY_STYLES['mars']['color'],
            ms=7, label='מאדים')
ax_cop.legend(loc='upper right', fontsize=8,
              facecolor='#1a1a2e', edgecolor='#334455',
              labelcolor='white')

# Time label
time_text = fig.text(0.5, 0.93, 't = 0.00 yr', ha='center',
                     fontsize=12, color='white',
                     fontfamily='monospace')

# ---------------------------------------------------------------------------
# Trail history storage
# ---------------------------------------------------------------------------
trail_hist = {
    'ptol': {k: ([], []) for k in BODY_STYLES},
    'cop':  {k: ([], []) for k in BODY_STYLES},
}

# ---------------------------------------------------------------------------
# Visibility state (toggled by checkboxes)
# ---------------------------------------------------------------------------
visible = {'sun': True, 'earth': True, 'mars': True}

# ---------------------------------------------------------------------------
# Slider  (time)
# ---------------------------------------------------------------------------
ax_slider = fig.add_axes([0.12, 0.08, 0.76, 0.03])
ax_slider.set_facecolor('#1a1a2e')
slider_t = Slider(ax_slider, label='זמן (שנים)',
                  valmin=0.0, valmax=T_MAX, valinit=0.0,
                  color='#4488FF', track_color='#1a1a2e')
slider_t.label.set_color('white')
slider_t.valtext.set_color('#aaaaff')

# ---------------------------------------------------------------------------
# Play / Pause button
# ---------------------------------------------------------------------------
ax_btn = fig.add_axes([0.47, 0.01, 0.07, 0.055])
btn_play = Button(ax_btn, '▶  / ⏸', color='#1a1a2e', hovercolor='#334455')
btn_play.label.set_color('white')
btn_play.label.set_fontsize(11)

# ---------------------------------------------------------------------------
# CheckButtons  (three checkboxes)
# ---------------------------------------------------------------------------
ax_check = fig.add_axes([0.01, 0.22, 0.09, 0.18])
ax_check.set_facecolor('#0d0d1a')
check = CheckButtons(
    ax_check,
    labels=['חמה', 'ארץ', 'מאדים'],
    actives=[True, True, True]
)
for rect in check.rectangles:
    rect.set_edgecolor('#888888')
    rect.set_facecolor('#1a1a2e')
for line_pair in check.lines:
    for line in line_pair:
        line.set_color('#aaaaff')
for txt in check.labels:
    txt.set_color('white')
    txt.set_fontsize(10)

# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------
state = {'t': 0.0, 'running': False}

# ---------------------------------------------------------------------------
# Update function
# ---------------------------------------------------------------------------
def update_frame(t):
    """Recompute all positions for time t and refresh artists."""
    sun_g,   earth_g,  mars_g  = geo_positions(t)
    sun_h,   earth_h,  mars_h  = helio_positions(t)

    positions = {
        'ptol': {'sun': sun_g,   'earth': earth_g,  'mars': mars_g},
        'cop':  {'sun': sun_h,   'earth': earth_h,  'mars': mars_h},
    }

    # Append to trail history
    for frame, pos_dict in positions.items():
        for key, pos in pos_dict.items():
            xs, ys = trail_hist[frame][key]
            xs.append(pos[0])
            ys.append(pos[1])
            if len(xs) > TRAIL_LEN:
                xs.pop(0)
                ys.pop(0)

    # Update artists
    dots_ref  = {'ptol': dots_ptol,  'cop': dots_cop}
    trail_ref = {'ptol': trails_ptol, 'cop': trails_cop}

    for frame in ('ptol', 'cop'):
        for key in BODY_STYLES:
            vis = visible[key]
            xs, ys = trail_hist[frame][key]
            dots_ref[frame][key].set_data([positions[frame][key][0]],
                                          [positions[frame][key][1]])
            dots_ref[frame][key].set_visible(vis)
            trail_ref[frame][key].set_data(xs, ys)
            trail_ref[frame][key].set_visible(vis)

    time_text.set_text(f't = {t:.2f} yr')


def animate(frame_num):
    if not state['running']:
        return
    state['t'] += DT
    if state['t'] > T_MAX:
        state['t'] = 0.0
        # clear trails on wrap-around
        for fr in trail_hist.values():
            for xs_ys in fr.values():
                xs_ys[0].clear()
                xs_ys[1].clear()

    slider_t.set_val(state['t'])   # update slider (also calls slider callback)


def on_slider(val):
    t = slider_t.val
    state['t'] = t
    # clear trails when slider is dragged manually
    for fr in trail_hist.values():
        for xs_ys in fr.values():
            xs_ys[0].clear()
            xs_ys[1].clear()
    update_frame(t)
    fig.canvas.draw_idle()


slider_t.on_changed(on_slider)


def toggle_play(event):
    state['running'] = not state['running']


btn_play.on_clicked(toggle_play)


def toggle_body(label):
    key_map = {'חמה': 'sun', 'ארץ': 'earth', 'מאדים': 'mars'}
    key = key_map[label]
    visible[key] = not visible[key]
    update_frame(state['t'])
    fig.canvas.draw_idle()


check.on_clicked(toggle_body)

# ---------------------------------------------------------------------------
# Animation
# ---------------------------------------------------------------------------
ani = animation.FuncAnimation(
    fig, animate,
    interval=30,       # ms between frames (~33 fps)
    blit=False,
    cache_frame_data=False,
)

# Draw initial frame
update_frame(0.0)

plt.show()
