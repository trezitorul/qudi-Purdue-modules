import cwave
from cwave import ShutterChannel
import time
import numpy as np

# create device handle
cw = cwave.CWave()
# connect to device
cw.connect('192.168.202.115') # change to 192.168.202.115 when testing if this script works
# The C-WAVE laser only accepts one connection at a time, but you can
# connect to 'localhost' while being connected via C-WAVE Control
# to use both your python program and C-WAVE Control in parallel
# via C-WAVE Control's connection multiplexing feature:
#cw.connect('localhost')
print("connected to CWave")

# turn on laser
if cw.get_laser() == False:
    cw.set_laser(True)
    time.sleep(300)

# set sutters to open
cw.set_shutter(ShutterChannel.Laser, True)
print("laser shutter open")
cw.set_shutter(ShutterChannel.Shg, True)
print("shg shutter open")
# dial IR wavelength 1100nm but also request SHG for 550nm
# Given that the second param is set to True, SHG wavelength is set as well to
# half of whatever the ip wavelength is
# the wavelength value in the GUI is SHG so double whatever gets passed in here
cw.dial(1204, True)
# give device some time to update its status bits

print("before locking: ", np.binary_repr(cw.get_status_bits()))

time.sleep(3)
# poll until both OPO_LOCK and SHG_LOCK are green
# something is up with this loop where its infinite looping
# FIGURE OUT THIS LOGIC SOON
while cw.get_dial_done():
    print("locking...")
    time.sleep(1)
print("OPO and SHG locked")

print(cw.get_dial_done())

# time.sleep(15)

print("after locking: ", np.binary_repr(cw.get_status_bits()))





###############################################
# DEVICE HAS NOW REACHED DESTINATION WAVELENGTH
###############################################

#
# Using the integrated signal generator to scan:
#
# configure settings (100ms Period, Triangle, 20% to 70%):
# this is doing Something to the piezo
# cw.set_opo_extramp_settings(100, cwave.ExtRampMode.Triangle, 20, 70)
# # use signal generator on opo
# cw.set_piezo_mode(cwave.PiezoChannel.Opo, cwave.PiezoMode.ExtRamp)

# # sleep 10s
# time.sleep(10)

# #
# # Moving the opo piezo manually via loop with wait time::
# #
# cw.set_piezo_manual_output(cwave.PiezoChannel.Opo, 0)
# cw.set_piezo_mode(cwave.PiezoChannel.Opo, cwave.PiezoMode.Manual)
# for value in range(0, 65535+1, 100):
#     # valid output values are: 0 - 65535
#     cw.set_piezo_manual_output(cwave.PiezoChannel.Opo, value)
#     print('Manual Output Value: {} / {}%'.format(value, int(value/65535*100)))
#     time.sleep(0.1)

# cw.disconnect()