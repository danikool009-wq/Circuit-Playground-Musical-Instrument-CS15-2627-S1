from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.3

while True:
    if cp.touch_A1:
        cp.pixels.fill((255, 0, 0))
        cp.play_tone(523, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A2:
        cp.pixels.fill((255, 80, 0))
        cp.play_tone(587, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A3:
        cp.pixels.fill((255, 200, 0))
        cp.play_tone(659, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A4:
        cp.pixels.fill((0, 255, 0))
        cp.play_tone(699, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A5:
        cp.pixels.fill((0, 255, 255))
        cp.play_tone(784, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A6:
        cp.pixels.fill((0, 0, 255))
        cp.play_tone(880, 0.3)
        cp.pixels.fill((0, 0, 0))

    if cp.touch_A7:
        cp.pixels.fill((180, 0, 255))
        cp.play_tone(988, 0.3)
        cp.pixels.fill((0, 0, 0))