import machine
import neopixel

LED_PIN = 2        # GP2 (you can change if needed)
TOTAL_LEDS = 30    # Set this to the full length of your strip
np = neopixel.NeoPixel(machine.Pin(LED_PIN), TOTAL_LEDS)

# Turn on first 5 LEDs to white
for i in range(5):
    np[i] = (255, 255, 255)   # (R, G, B)
np.write()

# Optional: turn all other LEDs off
for i in range(5, TOTAL_LEDS):
    np[i] = (0, 0, 0)
np.write()
