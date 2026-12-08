from ld2450 import parse_package
from machine import Pin, I2C
import sh1106
import time

i2c = I2C(0, scl=Pin(1), sda=Pin(2))
i2c = I2C(0, scl=Pin(1), sda=Pin(2))

oled_width = 128
oled_height = 64
oled = sh1106.SH1106_I2C(oled_width, oled_height, i2c)

display.sleep(false)
display.fill(0)