import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the files
env_file = "influxdata_2026-05-08T07_13_20Z.csv"
people_file = "people_counter.csv"

# Load environmental data
df_env = pd.read_csv(env_file, skiprows=[0, 1, 2])
df_env['time'] = pd.to_datetime(df_env['time'])
df_env = df_env.sort_values('time')

# Load people counter data
df_people = pd.read_csv(people_file)
df_people['time'] = pd.to_datetime(df_people['time'])
df_people = df_people.sort_values('time')

# 2. Basic cleaning (remove sensor-off zeros)
df_env = df_env[(df_env['CO2'] > 0) & (df_env['Temp'] > 0) & (df_env['Humidity'] > 0)]

# 3. Merge datasets
df = pd.merge_asof(df_env, df_people, on='time', direction='backward')
df['count'] = df['count'].fillna(0)

# 4. FILTER: Keep only data when People Count > 0
df_occupied = df[df['count'] > 0].copy()

# 5. NORMALIZATION: Scale everything 0 to 1 to show relationships
cols = ['CO2', 'Temp', 'Humidity', 'count']
df_norm = df_occupied.copy()

for col in cols:
    # Formula: (value - min) / (max - min)
    df_norm[col] = (df_norm[col] - df_norm[col].min()) / (df_norm[col].max() - df_norm[col].min())

# 6. Plotting
plt.figure(figsize=(14, 8))

# Plot Sensors as dots (scatter) to show density during occupied times
plt.scatter(df_norm['time'], df_norm['CO2'], color='tab:red', s=8, label='CO2 Trend', alpha=0.5)
plt.scatter(df_norm['time'], df_norm['Temp'], color='tab:orange', s=8, label='Temp Trend', alpha=0.5)
plt.scatter(df_norm['time'], df_norm['Humidity'], color='tab:blue', s=8, label='Humidity Trend', alpha=0.5)

# Plot People Count as a bold step line to see the "cause" clearly
plt.step(df_norm['time'], df_norm['count'], color='black', where='post', linewidth=3, label='People Count Trend')

# Formatting the visual
plt.title('Environment Relationship Plot\n(Only Occupied Times | All Data Normalized 0 to 1)', fontsize=16)
plt.xlabel('Time')
plt.ylabel('Normalized Scale (Min to Max)')
plt.legend(loc='upper left', bbox_to_anchor=(1, 1)) # Move legend outside
plt.grid(True, linestyle='--', alpha=0.3)
plt.tight_layout()

# Save and Show
plt.show()