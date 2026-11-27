// Multi-Mode 4-Bit Arithmetic Logic Unit (ALU) for Arduino Uno
// Inputs: A[3:0] = pins 2..5, B[3:0] = pins 6..9, Mode[2:0] = pins 10..12
// Output: Y[3:0] = pins A0..A3, Carry/Borrow = pin 13

const int A_PINS[4] = {2, 3, 4, 5};
const int B_PINS[4] = {6, 7, 8, 9};
const int S_PINS[3] = {10, 11, 12};
const int Y_PINS[4] = {A0, A1, A2, A3};
const int FLAG_PIN  = 13;

uint8_t readBus(const int* pins, int width) {
  uint8_t val = 0;
  for (int i = 0; i < width; i++) {
    if (digitalRead(pins[i]) == LOW) { // INPUT_PULLUP active-LOW switches
      val |= (1 << i);
    }
  }
  return val;
}

void writeBus(const int* pins, int width, uint8_t val) {
  for (int i = 0; i < width; i++) {
    digitalWrite(pins[i], (val >> i) & 0x01);
  }
}

void setup() {
  for (int i = 0; i < 4; i++) {
    pinMode(A_PINS[i], INPUT_PULLUP);
    pinMode(B_PINS[i], INPUT_PULLUP);
    pinMode(Y_PINS[i], OUTPUT);
  }
  for (int i = 0; i < 3; i++) {
    pinMode(S_PINS[i], INPUT_PULLUP);
  }
  pinMode(FLAG_PIN, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  uint8_t a = readBus(A_PINS, 4);
  uint8_t b = readBus(B_PINS, 4);
  uint8_t mode = readBus(S_PINS, 3);
  uint8_t y = 0;
  bool flag = false;

  switch (mode) {
    case 0: { uint8_t sum = a + b; y = sum & 0x0F; flag = (sum > 15); break; } // ADD
    case 1: { flag = (a < b); y = (a - b) & 0x0F; break; }                     // SUB
    case 2: y = (a & b) & 0x0F; break;                                         // AND
    case 3: y = (a | b) & 0x0F; break;                                         // OR
    case 4: y = (a ^ b) & 0x0F; break;                                         // XOR
    case 5: y = (~a) & 0x0F; break;                                            // NOT A
    default: y = 0; break;
  }

  writeBus(Y_PINS, 4, y);
  digitalWrite(FLAG_PIN, flag ? HIGH : LOW);
  delay(100);
}
