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

left_front_motor = Motor(Ports.PORT1, GearSetting.RATIO_6_1, True)
left_mid_motor = Motor(Ports.PORT19, GearSetting.RATIO_6_1, True)
left_back_motor = Motor(Ports.PORT17, GearSetting.RATIO_6_1, True)
right_front_motor = Motor(Ports.PORT2, GearSetting.RATIO_6_1, False)
right_mid_motor = Motor(Ports.PORT18, GearSetting.RATIO_6_1, False)
right_back_motor = Motor(Ports.PORT20, GearSetting.RATIO_6_1, False)

left_motor_group = MotorGroup(left_front_motor, left_mid_motor, left_back_motor)
right_motor_group = MotorGroup(right_front_motor, right_mid_motor, right_back_motor)

wait (0.1, SECONDS)

log = []

for i in range(200):
    if i < 25: speed = 0
    elif i < 175: speed = 100
    else: speed = 0

    left_motor_group.spin(FORWARD, 11.5 * (speed / 100.0), VOLT) # type: ignore
    right_motor_group.spin(FORWARD, 11.5 * (speed / 100.0), VOLT) # type: ignore

    log.append([speed,
               left_front_motor.position(RotationUnits.REV), left_front_motor.velocity(VelocityUnits.PERCENT), left_front_motor.torque(TorqueUnits.NM),
               left_mid_motor.position(RotationUnits.REV), left_mid_motor.velocity(VelocityUnits.PERCENT), left_mid_motor.torque(TorqueUnits.NM),
               left_back_motor.position(RotationUnits.REV), left_back_motor.velocity(VelocityUnits.PERCENT), left_back_motor.torque(TorqueUnits.NM),
               right_front_motor.position(RotationUnits.REV), right_front_motor.velocity(VelocityUnits.PERCENT), right_front_motor.torque(TorqueUnits.NM),
               right_mid_motor.position(RotationUnits.REV), right_mid_motor.velocity(VelocityUnits.PERCENT), right_mid_motor.torque(TorqueUnits.NM),
               right_back_motor.position(RotationUnits.REV), right_back_motor.velocity(VelocityUnits.PERCENT), right_back_motor.torque(TorqueUnits.NM)
               ])

    wait (10, MSEC)

left_motor_group.stop(COAST)
right_motor_group.stop(COAST)

wait (0.1, SECONDS)

print("speed, lfm POS, lfm VEL, lfm TRQ, lmm POS, lmm VEL, lmm TRQ, lbm POS, lbm VEL, lbm TRQ, rfm POS, rfm VEL, rfm TRQ, rmm POS, rmm VEL, rmm TRQ, rbm POS, rbm VEL, rbm TRQ")

for i in range(200):
    log_entry = log[i]
    print(log_entry[0], ",",
          log_entry[1], ",",
          log_entry[2], ",",
          log_entry[3], ",",
          log_entry[4], ",",
          log_entry[5], ",",
          log_entry[6], ",",
          log_entry[7], ",",
          log_entry[8], ",",
          log_entry[9], ",",
          log_entry[10], ",",
          log_entry[11], ",",
          log_entry[12], ",",
          log_entry[13], ",",
          log_entry[14], ",",
          log_entry[15], ",",
          log_entry[16], ",",
          log_entry[17], ",",
          log_entry[18]
          )
    wait(50, MSEC)
    