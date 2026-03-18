#include <WiFi.h>

// WiFi credentials
const char *ssid = "YOUR_WIFI";
const char *password = "YOUR_PASSWORD";

// Sensor pins
int flowSensorPin = 4;
int pressureSensorPin = 34;

float flowValue = 0;
float pressureValue = 0;

// Threshold for leak detection
float flowThreshold = 2.0;
float pressureThreshold = 1.5;

void setup()
{
    Serial.begin(115200);
    pinMode(flowSensorPin, INPUT);
    pinMode(pressureSensorPin, INPUT);

    // Connect to WiFi
    WiFi.begin(ssid, password);
    Serial.print("Connecting to WiFi");

    while (WiFi.status() != WL_CONNECTED)
    {
        delay(500);
        Serial.print(".");
    }

    Serial.println("\nConnected!");
}

void loop()
{
    // Read sensor data
    flowValue = analogRead(flowSensorPin) * (5.0 / 1023.0);
    pressureValue = analogRead(pressureSensorPin) * (5.0 / 1023.0);

    Serial.print("Flow: ");
    Serial.println(flowValue);

    Serial.print("Pressure: ");
    Serial.println(pressureValue);

    // Leak Detection Logic
    if (flowValue < flowThreshold || pressureValue < pressureThreshold)
    {
        Serial.println("⚠️ Leak Detected!");
    }
    else
    {
        Serial.println("✅ System Normal");
    }

    delay(2000);
}