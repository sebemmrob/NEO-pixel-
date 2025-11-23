#makes LED on pico flash

import board # gives access to hardware on board
import digitalio # lets you access hardware as I/O
import time # yk

#initialises the LED pin and sets to output. then sets that to variable led
led = digitalio.DigitalInOut(board.LED) 
led.direction = digitalio.Direction.OUTPUT 

#makes the LED flash
while True:
    print("running")
    led.value = True
    time.sleep(0.1)
    led.value = False
    time.sleep(0.1)
