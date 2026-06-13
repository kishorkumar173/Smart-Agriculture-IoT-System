#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT11

#define SOIL_SENSOR A0
#define LDR_SENSOR A1
#define WATER_SENSOR A2
#define PUMP_LED 7

DHT dht(DHTPIN, DHTTYPE);

int soilThreshold = 35;
int waterThreshold = 20;
int tempThreshold = 35;

void setup() {

  Serial.begin(9600);

  dht.begin();

  pinMode(PUMP_LED, OUTPUT);

  Serial.println("Smart Agriculture Monitoring Started");
}

void loop() {

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int soilRaw = analogRead(SOIL_SENSOR);
  int lightRaw = analogRead(LDR_SENSOR);
  int waterRaw = analogRead(WATER_SENSOR);

  int soilMoisture =
      map(soilRaw, 0, 1023, 100, 0);

  int waterLevel =
      map(waterRaw, 0, 1023, 0, 100);

  bool pumpStatus = false;

  if (soilMoisture < soilThreshold) {

    digitalWrite(PUMP_LED, HIGH);

    pumpStatus = true;

  } else {

    digitalWrite(PUMP_LED, LOW);
  }

  Serial.println(
    "===== SMART AGRICULTURE REPORT ====="
  );

  Serial.print("Temperature: ");
  Serial.print(temperature);
  Serial.println(" °C");

  Serial.print("Humidity: ");
  Serial.print(humidity);
  Serial.println(" %");

  Serial.print("Soil Moisture: ");
  Serial.print(soilMoisture);
  Serial.println(" %");

  Serial.print("Light Intensity: ");
  Serial.println(lightRaw);

  Serial.print("Water Level: ");
  Serial.print(waterLevel);
  Serial.println(" %");

  Serial.print("Pump Status: ");

  if (pumpStatus) {
    Serial.println("ON");
  } else {
    Serial.println("OFF");
  }

  Serial.println("\nAlerts:");

  if (soilMoisture < soilThreshold) {
    Serial.println("⚠️ Dry Soil Alert");
  }

  if (temperature > tempThreshold) {
    Serial.println("🔥 High Temperature Alert");
  }

  if (waterLevel < waterThreshold) {
    Serial.println("🚨 Low Water Level Alert");
  }

  if (lightRaw < 300) {
    Serial.println("💡 Low Light Alert");
  }

  Serial.println();

  delay(5000);
}