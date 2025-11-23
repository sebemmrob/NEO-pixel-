import board
import neopixel
import time
import random

num_pixels = 64
pixels = neopixel.NeoPixel(board.GP0,num_pixels)
pixels.brightness = 1

while True:
    for i in range(24,40):
        pixels[i] = (255,0,0)
    for j in range(8,24):
        pixels[j] = (0,255,0)
    for k in range(40,56):
        pixels[k] = (0,0,255) 