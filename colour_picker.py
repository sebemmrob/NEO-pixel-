import board
import neopixel
import time
import random
 
num_pixels = 64
pixels = neopixel.NeoPixel(board.GP0,num_pixels)
pixels.brightness = 1
 
while True:
    userinp = input("what colour? ")
    if userinp == "blue":
        pixels.fill((0,0,255))
    elif userinp == "red":
        pixels.fill((255,0,0))
    elif userinp == "green":
        pixels.fill ((0,255,0))
    elif userinp == "sun":
        pixels.fill((255,100,5))