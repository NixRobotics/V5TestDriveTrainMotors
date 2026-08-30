# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       Nick                                                         #
# 	Created:      11/9/2025, 8:32:07 PM                                        #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

brain.screen.print("Hello V5")

IS_6MOTORS = False
MAX_TORQUE = 1.05 / 3 # Green cartridge is 1.05, Blue is 1/3 of this and Red is 2x of this

# Motors on left side
left_front_motor = Motor(Ports.PORT1, GearSetting.RATIO_6_1, True)
left_back_motor = Motor(Ports.PORT13, GearSetting.RATIO_6_1, True)
if IS_6MOTORS:
    left_mid_motor = Motor(Ports.PORT3, GearSetting.RATIO_6_1, True)
else:
    left_mid_motor = None

# Motors on right side
right_front_motor = Motor(Ports.PORT3, GearSetting.RATIO_6_1, False)
right_back_motor = Motor(Ports.PORT12, GearSetting.RATIO_6_1, False)
if IS_6MOTORS:
    right_mid_motor = Motor(Ports.PORT6, GearSetting.RATIO_6_1, False)
else:
    right_mid_motor = None

# List of all motors for easy iteration
all_motors = [left_front_motor, left_mid_motor, left_back_motor, right_front_motor, right_mid_motor, right_back_motor]
all_motor_headers = ["lfm", "lmm", "lbm", "rfm", "rmm", "rbm"]
all_motor_units = ["POS", "VEL", "TRQ"]

wait (0.1, SECONDS)

log = []

# Run ramp test
TOTAL_SAMPLES = 200
RAMP_START = 25
RAMP_END = 175
MAX_VOLTAGE = 12.0

PRINT_DELAY = 250 # ms between samples. Set to around 250 for wireless or 50 for USB
    
for i in range(TOTAL_SAMPLES):
    if i < RAMP_START: speed = 0.0
    elif i < RAMP_END: speed = float(i - RAMP_START) * 100.0 / (RAMP_END - RAMP_START)
    else: speed = 0.0

    for motor in all_motors:
        if motor is not None:
            motor.spin(FORWARD, MAX_VOLTAGE * (speed / 100.0), VOLT) # type: ignore

    entry = [speed]
    for motor in all_motors:
        if motor is not None:
            entry.append(motor.position(RotationUnits.REV))
            entry.append(motor.velocity(VelocityUnits.PERCENT))
            torque_percent = motor.torque(TorqueUnits.NM) / MAX_TORQUE * 100.0
            entry.append(torque_percent)
        else:
            entry.append(0.0)
            entry.append(0.0)
            entry.append(0.0)

    log.append(entry)

    wait (10, MSEC)

for motor in all_motors:
    if motor is not None:
        motor.stop(COAST)

wait (0.1, SECONDS)

output = "idx, speed, "
for j in range(0, len(all_motor_headers)):
    header = all_motor_headers[j]
    for k in range(0, len(all_motor_units)):
        unit = all_motor_units[k]
        if j == len(all_motor_headers) - 1 and k == len(all_motor_units) - 1:
            output += "{} {}".format(header, unit)
        else:
            output += "{} {}, ".format(header, unit)
print(output)

for i in range(TOTAL_SAMPLES):
    log_entry = log[i]
    log_length = len(log_entry)
    output = "{}, {}, ".format(i, log_entry[0])

    for j in range(1, log_length):
        if j < log_length - 1:
            output += "{}, ".format(log_entry[j])
        else:
            output += "{}".format(log_entry[j])

    print(output)
    wait(PRINT_DELAY, MSEC)
    