# Smart Forest Fire Emergency Alert System with Visualization
# by Divya Priya S

import time
import matplotlib.pyplot as plt

print("=== SMART FOREST FIRE EMERGENCY ALERT SYSTEM ===")

# Get environmental inputs
temperature = float(input("Enter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
wind_speed = float(input("Enter Wind Speed (km/h): "))

# Decision logic
if temperature > 35 and humidity < 40 and wind_speed > 10:
    alert = "🚨 HIGH RISK of Forest Fire!"
    level = "High"
    print("\n🔥 ALERT SENT TO EMERGENCY AUTHORITIES 🔥")
    print("Contacting local forest department...")
    time.sleep(2)
    print("✅ Emergency Request Sent Successfully.")
elif temperature > 30 and humidity < 50:
    alert = "⚠️ MODERATE RISK of Forest Fire."
    level = "Moderate"
    print("\n📡 Monitoring... Situation under observation.")
else:
    alert = "✅ LOW RISK. Conditions are Safe."
    level = "Low"
    print("\n✅ No emergency detected. All safe.")

# Display system summary
print("\n---- SYSTEM SUMMARY ----")
print(f"Temperature: {temperature}°C")
print(f"Humidity: {humidity}%")
print(f"Wind Speed: {wind_speed} km/h")
print(f"Risk Level: {alert}")
print("-------------------------")

# Advice
if level == "High":
    print("Advice: Inform forest officials, stay alert, and avoid open flames.")
elif level == "Moderate":
    print("Advice: Avoid burning dry leaves and keep monitoring.")
else:
    print("Advice: No immediate danger, conditions stable.")

# ----- Visualization -----
# Bar chart for the three input parameters
params = ['Temperature (°C)', 'Humidity (%)', 'Wind Speed (km/h)']
values = [temperature, humidity, wind_speed]
colors = ['red', 'skyblue', 'orange']

plt.bar(params, values, color=colors)
plt.title("Forest Fire Condition Parameters")
plt.xlabel("Parameters")
plt.ylabel("Values")
plt.ylim(0, max(values) + 10)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Show fire risk level visually
plt.text(0.5, max(values) - 5, f"Risk Level: {level}", fontsize=12, color='darkred', ha='center')

plt.show()

import matplotlib.pyplot as plt

# 1️⃣ Pie chart for contribution of each factor
plt.figure(figsize=(6,6))
plt.pie(values, labels=params, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Contribution of Factors to Fire Risk")
plt.show()

# 2️⃣ Horizontal bar chart with color-coded risk level
plt.figure(figsize=(6,3))
risk_colors = {'High':'red', 'Moderate':'orange', 'Low':'green'}
plt.barh(['Fire Risk Level'], [1], color=risk_colors[level])
plt.text(0, 0, f"{level} Risk", fontsize=14, color='white', fontweight='bold', va='center')
plt.xlim(0,1)
plt.yticks([])
plt.xticks([])
plt.title(" Fire Risk Indicator")
plt.show()

