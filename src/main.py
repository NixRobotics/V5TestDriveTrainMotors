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

lfm = Motor(Ports.PORT12, GearSetting.RATIO_6_1, True)
lrm = Motor(Ports.PORT11, GearSetting.RATIO_6_1, True)
rfm = Motor(Ports.PORT20, GearSetting.RATIO_6_1, False)
rrm = Motor(Ports.PORT19, GearSetting.RATIO_6_1, False)

lmg = MotorGroup(lfm, lrm)
rmg = MotorGroup(rfm, rrm)

wait (0.1, SECONDS)

log = []

for i in range(200):
    if i < 25: speed = 0
    elif i < 175: speed = 100
    else: speed = 0

    lmg.spin(FORWARD, 11.5 * (speed / 100.0), VOLT) # type: ignore
    rmg.spin(FORWARD, 11.5 * (speed / 100.0), VOLT) # type: ignore

    log.append([speed,
               lfm.velocity(VelocityUnits.PERCENT), lfm.torque(TorqueUnits.NM),
               lrm.velocity(VelocityUnits.PERCENT), lrm.torque(TorqueUnits.NM),
               rfm.velocity(VelocityUnits.PERCENT), rfm.torque(TorqueUnits.NM),
               rrm.velocity(VelocityUnits.PERCENT), rrm.torque(TorqueUnits.NM)
               ])

    wait (10, MSEC)

lmg.stop(COAST)
rmg.stop(COAST)

wait (0.1, SECONDS)

print("speed, lfm VEL, lfm TRQ, lrm VEL, lrm TRQ, rfm VEL, rfm TRQ, rrm VEL, rrm TRQ")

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
          log_entry[8]
          )
    wait(50, MSEC)
    