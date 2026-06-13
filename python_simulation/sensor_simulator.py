import random


def generate_sensor_data():
    """
    Generate simulated smart agriculture sensor data
    """

    soil_moisture = random.randint(20, 90)
    temperature = random.randint(20, 40)
    humidity = random.randint(30, 90)
    light_intensity = random.randint(200, 1000)
    water_level = random.randint(10, 100)

    return {
        "soil_moisture": soil_moisture,
        "temperature": temperature,
        "humidity": humidity,
        "light_intensity": light_intensity,
        "water_level": water_level
    }