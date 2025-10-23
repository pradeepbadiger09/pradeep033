# temperature_alert.py

temperature = float(input("Enter temperature in °C: "))

if temperature < 20:
    status = "Cold"
elif 20 <= temperature <= 30:
    status = "Normal"
else:
    status = "Hot"

print(f"Temperature: {temperature}°C")
print(f"Status: {status}")
