from __future__ import print_function

import config
import rtmidi
import requests


import logging
import sys
import time

from rtmidi.midiutil import open_midiinput

seerver = config.globals["ledfx"]



log = logging.getLogger('midiin_callback')
logging.basicConfig(level=logging.DEBUG)

url = config.globals["ledfx"] + "/api/scenes"
print(url)
res = requests.put(url, json={"id":"allstrobes","action":"activate"})
print("Status Code:", res.status_code)
print("Response Body:", res.content.decode())

def activateScene(scene):
    url = config.globals["ledfx"] + "/api/scenes"
    print(url)
    res = requests.put(url, json={"id":scene,"action":"activate"})
    print("Status Code:", res.status_code)
    print("Response Body:", res.content.decode())


class MidiInputHandler(object):
    def __init__(self, port):
        self.port = port
        self._wallclock = time.time()

    def __call__(self, event, data=None):
        message, deltatime = event
        # self._wallclock += deltatime
        # print("[%s] @%0.6f %r" % (self.port, self._wallclock, message))
        # [144, 1, 127]

        if (message[1] == 1):
            print("we have 1")
            activateScene("allstrobes")
        if (message[1] == 2):
            # print("we have 1")
            activateScene("fades")
            
            
        if (message[1] == 3):
            activateScene("blue-1")
        if (message[1] == 4):
            activateScene("blue")   
        if (message[1] == 5):
            activateScene("yellow")   
        if (message[1] == 6):
            activateScene("green")   
        
# Prompts user for MIDI input port, unless a valid port number or name
# is given as the first argument on the command line.
# API backend defaults to ALSA on Linux.
port = sys.argv[1] if len(sys.argv) > 1 else None

try:
    midiin, port_name = open_midiinput(port)
except (EOFError, KeyboardInterrupt):
    sys.exit()

print("Attaching MIDI input callback handler.")
midiin.set_callback(MidiInputHandler(port_name))

print("Entering main loop. Press Control-C to exit.")
try:
    # Just wait for keyboard interrupt,
    # everything else is handled via the input callback.
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print('')
finally:
    print("Exit.")
    midiin.close_port()
    del midiin