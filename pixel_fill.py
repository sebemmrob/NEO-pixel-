## to do
#connect to spotify/audio output of device to get bpm data12


import board
import neopixel
import time
import random
num_pixels = 64

pixels = neopixel.NeoPixel(board.GP0,num_pixels)
pixels.brightness = 0.3


def swipe(bpmfunc):
    print("running swipe function")
    while True:
        a = random.randint(0,255)
        b = random.randint(0,255)
        c = random.randint(0,255)
        for i in range(num_pixels):
            pixels[i] = ((a,b,c))
        time.sleep(bpmfunc)

def total_random(bpmfunc):
    print("running total_random function")
    while True:
        for i in range(num_pixels):
            a = random.randint(0,255)
            b = random.randint(0,255)
            c = random.randint(0,255)
            pixels[i] = ((a,b,c))
        time.sleep(bpmfunc)

def whole_random(bpmfunc):
    print("running whole_random function")
    while True:
        
        a = random.randint(0,255)
        b = random.randint(0,255)
        c = random.randint(0,255)
        pixels.fill((a,b,c))
        time.sleep(bpmfunc)


userinp1 = int(input("input bpm: "))
bpm = 60/userinp1

userinp2 = int(input("ratio: "))
bpm_ratio = bpm/userinp2
               
userinp3 = input(" \n 1.swipe \n 2.total random \n 3.whole random ")
if userinp3 == "1":
    print("swipe selected")
    swipe(bpm_ratio)
if userinp3 == "2":
    print("total random selected")
    total_random(bpm_ratio)
if userinp3 == "3":
    print("whole random selected")
    whole_random(bpm_ratio)



