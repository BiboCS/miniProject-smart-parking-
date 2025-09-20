from gpiozero import DigitalInputDevice, AngularServo,LED
##from RPLCD.i2c import CharLCD
from time import sleep
led1 = LED(12)
led2 = LED(26)

# IR sensors
ir_in = DigitalInputDevice(20)   # مدخل
ir_out = DigitalInputDevice(16)  # مخرج

# Servo gate
servo = AngularServo(21, min_angle=0, max_angle=180)

# LCD (I2C address غالباً 0x27 أو 0x3F)
##lcd = CharLCD('PCF8574', 0x27)   # جرّب 0x3F لو 0x27 مش شغال

# Variables
count = 0
max_capacity = 9

# Function to update LCD
def display_count():
   ## lcd.clear()
    if count < max_capacity:
        print(f"Cars: {count}\n")
        print(f"Free: {max_capacity - count}")
    else:
        print("Parking FULL!")

# Function to open gate
def open_gate():
    servo.angle = 180
    sleep(2)
def close_gate():
    servo.angle = 0
    sleep(2)

# Initial display
display_count()

# Main loop
while True:
    # Car entering
    if ir_in.value == 0:
        if count < max_capacity:
            while ir_in.value == 0:
             open_gate()
             led1.on()
            count += 1
            close_gate()
            led1.off()
            display_count()
            print("Car Entered, Count:", count)


        else:
            print("Parking FULL!")


    # Car exiting
    if ir_out.value == 0:
        if count > 0:
            while ir_out.value == 0:
                open_gate()
                led2.on()
            count -= 1
            close_gate()
            led2.off()
            display_count()
        display_count()
        print("Car Exited, Count:", count)
        sleep(1)