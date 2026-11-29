int motorPin = 9;
const int sensorPin = A0;

void setup() {
    pinMode(motorPin, OUTPUT);
    Serial.begin(9600);
    Serial.println("Temperature_C,Motor_State");
    //headers for csv
}

void loop() {
    int reading = analogRead(sensorPin);

    float voltage = reading * (5.0 / 1023.0);
    float temperatureC = (voltage - 0.5) * 100.0;
    //convert readings to temperature
    if (temperatureC > 30) {
        digitalWrite(motorPin, HIGH);
        Serial.print(temperatureC, 2);
        Serial.println(",ON");
        //turn on
    } else {
        digitalWrite(motorPin, LOW);
        Serial.print(temperatureC, 2);
        Serial.println(",OFF");
        //turn off
    }

}