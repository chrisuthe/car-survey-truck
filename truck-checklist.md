# Car Survey: truck check

APK: car-survey-0.1.1.apk in this folder, the published one (tag survey-v0.1.1).
SHA-256 6cc850dace62d589a9d1ab15035ea076e7af6bd5e53a37c59a8b8cb297f0da1c
Truck: id 2687350. Keep this folder and the zip out of any repository.
Needs: the truck on Wi-Fi, adb, a passenger for a two-minute drive. Steps 25 and 28 are optional.

## Install
1. `adb -s <unit> shell pm list packages | grep carsurvey` is empty. WK2 Climate and the factory bar work.
2. In the unit's browser download https://github.com/chrisuthe/7870-Projects/releases/download/survey-v0.1.1/car-survey-0.1.1.apk and open it, as the tester would. Note each question word for word (unknown source, Play Protect).
3. Open Car Survey. Location: first DON'T ALLOW. Notifications: allow. Car: ANOTHER CAR. Details: SKIP.

## Snapshot and buttons
4. Current setting. The bottom line says "Connected" and "CAN 2687350". If not after 10 s: stop, send a picture.
5. CONTINUE. "Full raw data?" comes. Leave it off.
6. Snapshot: hands off for 20 s, it ends by itself.
7. A/C, fan up, driver temperature up: I'M DOING IT NOW, then the truck's own button once. Note the signals listed (we expect 11, 21, 27). SKIP the rest.
8. **SEND ONE PRESS, UNDO or "Touch tests" must not appear anywhere.** If one does: do not touch it, take a picture, stop.
9. MORE, CHANGE THE CAR, Cadillac CTS (BNR). Current setting, DO IT ALL AGAIN, go to the end with SKIP: still no touch tests. Change the car back. Do not change the CAN setting.
10. During all this: factory bar, WK2 Climate, steering wheel keys, reverse camera as before?

## Drive, with a passenger
11. Open Drive. It must say that the app may not use the speed from GPS, with ALLOW. Tap ALLOW. Did Android ask? Allow it.
12. "I am a passenger.", START, two minutes with a full stop, STOP. Was there ever anything but STOP? Did the screen stay on?

## What no emulator could show
13. Audio: one tone at level 1, heard? With the radio on: does it say that another app has the sound, and does the radio come back?
14. In a section, open the unit's own settings for a minute and come back: still recording?
15. Ignition off until the unit sleeps, on again: does Home offer RESUME, and is nothing recorded before it is tapped?
16. A section left alone for 30 minutes: "Recording has stopped."
17. In a section, note the time, tap something, and within 5 s use Force stop in Android's settings. Open the app again: RESUME? Lines from the last 2 s before the stop may be missing, older ones may not.
18. Apps and restarts: OPEN USAGE ACCESS opens the right screen, Car Survey can be switched on, READ IT NOW with the box off says "Saved: N events."
19. Notes: type one made-up word, the marker.

## Export
20. EXPORT, SAVE. Note the list and the sizes. Was it saved to Downloads? (If it says the app's own folder, note the word in brackets.) Does the unit's file app show it?
21. SHARE opens the chooser (cancel it). SAVE A COPY: does it offer a stick? Try one.
22. Vendor ticks: leave com.syu.air off.
23. `adb -s <unit> pull "/sdcard/Download/carsurvey-<date>.zip" <this folder>`
24. `adb -s <unit> logcat -b crash -d | grep carsurvey`: nothing. No crash.txt in the zip.
25. Optional: one call with the phone's Bluetooth on, in a run of its own, tick off, export again.

## Read it
26. `python -I check.py <zip>`. Expected: ids {2687350}; 1019's shape BOX_2E, with types 33, 39, 40; payloads 0; gps lines from the drive with a plausible top speed; press lines []; `input` lines, one for each section, tool=1 and source=4098
    if the truck's screen reports fingers as the app expects; `bus` lines only where the connection changed; device.json with property values. Read every property value and report.txt once by eye; the marker is in report.txt.
27. Put real private values (phone numbers, contact names, Wi-Fi names, plate, VIN, home coordinates to 3 decimals, `getprop ro.serialno`, `settings get secure android_id` and `bluetooth_address`, `settings get global device_name`) into a
    text file outside any repository, one per line, then `python -I search.py <zip> <file>`. No term may be found. Delete the file afterwards. The marker must not be in steps.jsonl or events.jsonl.
28. Optional, and it changes how the truck works while it is set: another CAN setting once and back, with a section running, to see that the app notices.

## After
29. Uninstall. The zip in Downloads is still there. WK2 Climate and the factory bar as before.

Send back: what you noted, check.py's output, and which term numbers search.py found (never the values).
The touch path cannot be tried on the truck.
