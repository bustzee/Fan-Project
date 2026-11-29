int motorPin = 9;
const int sensorPin = A0;

void setup() {
    pinMode(motorPin, OUTPUT);
    Serial.begin(9600);
    Serial.println("Temperature_C,Motor_State,Motor_Speed");
    //headers for csv
}

void loop() {
    int reading = analogRead(sensorPin);

    float voltage = reading * (5.0 / 1023.0);
    float temperatureC = (voltage - 0.5) * 100.0;
    //convert readings to temperature

    if (temperatureC > 30) {
        int motorSpeed = 100 + (int)((temperatureC - 30.0) * 15.5);
        motorSpeed = constrain(motorSpeed, 100, 255);

        analogWrite(motorPin, motorSpeed);

        Serial.print(temperatureC, 2);
        Serial.print(",ON,");
        Serial.println(motorSpeed);
        //turn on
    } else {
        analogWrite(motorPin, 0);
        Serial.print(temperatureC, 2);
        Serial.println(",OFF,0");
        //turn off
    }

}