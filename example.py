import fastf1
import fastf1.plotting
import matplotlib.pyplot as plt

fastf1.Cache.enable_cache('f1_cache')  # creates a local cache folder

# Load any session — change year, race, session type
session = fastf1.get_session(2024, 'Bahrain', 'Q')
session.load()

# Pick a driver
driver = 'VER'
lap = session.laps.pick_driver(driver).pick_fastest()
telemetry = lap.get_telemetry()

fig, axes = plt.subplots(4, 1, figsize=(14, 10), sharex=True)
fig.suptitle(f'{driver} Fastest Lap — Bahrain 2024 Qualifying', fontsize=14)

axes[0].plot(telemetry['Distance'], telemetry['Speed'], color='#e8002d')
axes[0].set_ylabel('Speed (km/h)')

axes[1].plot(telemetry['Distance'], telemetry['Throttle'], color='#00d2be')
axes[1].set_ylabel('Throttle %')

axes[2].plot(telemetry['Distance'], telemetry['Brake'], color='#ff8700')
axes[2].set_ylabel('Brake')

axes[3].plot(telemetry['Distance'], telemetry['DRS'], color="#ff0000")
axes[3].set_ylabel('DRS')
axes[3].set_xlabel('Distance (m)')

plt.tight_layout()
plt.savefig('ver_bahrain_q.png', dpi=150, bbox_inches='tight')
plt.show()