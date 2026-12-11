// TRAFFICMIND AI tabletop LED demo only. Never connect to road signal equipment.
const int pins[4][3]={{13,12,14},{27,26,25},{33,32,23},{19,18,5}};
const char* names[4]={"NORTH","SOUTH","EAST","WEST"};
String line;
void allRed(){for(int r=0;r<4;r++){digitalWrite(pins[r][0],HIGH);digitalWrite(pins[r][1],LOW);digitalWrite(pins[r][2],LOW);}}
void yellow(int r){allRed();digitalWrite(pins[r][0],LOW);digitalWrite(pins[r][1],HIGH);}
void green(int r){allRed();digitalWrite(pins[r][0],LOW);digitalWrite(pins[r][2],HIGH);}
int indexOf(String s){for(int i=0;i<4;i++)if(s==names[i])return i;return -1;}
void setup(){Serial.begin(115200);for(int r=0;r<4;r++)for(int c=0;c<3;c++)pinMode(pins[r][c],OUTPUT);allRed();Serial.println("Bench demo ready; ALL_RED.");}
void loop(){if(!Serial.available())return;line=Serial.readStringUntil('\n');line.trim();line.toUpperCase();if(line=="ALL_RED"){allRed();Serial.println("OK ALL_RED");return;}int r=indexOf(line);if(r<0){Serial.println("ERROR: invalid road");return;}yellow(r);delay(3000);allRed();delay(2000);green(r);Serial.print("OK GREEN ");Serial.println(names[r]);}
