# ESP32 tabletop LED model (optional)

Only for a low-voltage tabletop model with 12 individual LEDs. Never connect to real road signals. For each LED: GPIO → 220Ω resistor → LED anode; LED cathode → GND. Check your board pinout and boot-strapping pins. Suggested proposal mapping: North R/Y/G 13/12/14; South 27/26/25; East 33/32/23; West 19/18/5. Change pins if your board requires it. This firmware is not a certified controller.
