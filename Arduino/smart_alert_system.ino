#include <DHT.h>

#define DHTPIN 3
#define DHTTYPE DHT11
#define FLAME_PIN 4
#define PIR_PIN 2

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600); // baud rate - 9600 bps
  dht.begin();  // sensor begin
  pinMode(FLAME_PIN, INPUT); // read digital input on flame pin 4
  pinMode(PIR_PIN, INPUT); // read digital input on pir pin 2
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  int flame = digitalRead(FLAME_PIN); // Assuming Active High for this example
  int pir = digitalRead(PIR_PIN);

  // Send as: temp,hum,flame,pir
  Serial.print(t); Serial.print(",");
  Serial.print(h); Serial.print(",");
  Serial.print(flame); Serial.print(",");
  Serial.println(pir);
  
  delay(2000); // Match your 2s requirement - its in ms
}