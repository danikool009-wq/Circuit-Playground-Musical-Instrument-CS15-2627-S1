from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.3

frequencies = [523, 587, 659, 699, 784, 880, 988]
colors = [(255, 0, 0), (255, 80, 0), (255, 200, 0), (0, 255, 0), (0, 255, 255), (0, 0, 255), (180, 0, 255)]

recording = False
recorded_notes = []


def play_note(number):
    cp.pixels.fill(colors[number])
    cp.play_tone(frequencies[number], 0.3)
    cp.pixels.fill((0, 0, 0))
    if recording:
        recorded_notes.append(number)


while True:
    if cp.button_a:
        if recording:
            recording = False
            cp.red_led = False
        else:
            recorded_notes = []
            recording = True
            cp.red_led = True
        while cp.button_a:
            pass

    if cp.button_b:
        if recording == False and len(recorded_notes) > 0:
            for number in recorded_notes:
                cp.pixels.fill(colors[number])
                cp.pixels[0] = (0, 255, 0)
                cp.play_tone(frequencies[number], 0.3)
                cp.stop_tone()
                cp.pixels.fill((0, 0, 0))
        while cp.button_b:
            pass

    if cp.touch_A1:
        play_note(0)
        while cp.touch_A1:
            pass

    if cp.touch_A2:
        play_note(1)
        while cp.touch_A2:
            pass

    if cp.touch_A3:
        play_note(2)
        while cp.touch_A3:
            pass

    if cp.touch_A4:
        play_note(3)
        while cp.touch_A4:
            pass

    if cp.touch_A5:
        play_note(4)
        while cp.touch_A5:
            pass

    if cp.touch_A6:
        play_note(5)
        while cp.touch_A6:
            pass

    if cp.touch_A7:
        play_note(6)
        while cp.touch_A7:
            pass