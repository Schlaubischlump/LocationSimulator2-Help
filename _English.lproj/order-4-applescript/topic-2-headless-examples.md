---
title: Headless Examples
group: AppleScript
order: 2
---

**List all devices**

This example lists all currently connected devices. Each device is identified by its UUID.

``` applescript
tell application "LocationSimulator"
    set mydevices to get every device
    log mydevices
    -- device id F0218413-D540-4EA6-A391-C59660EDD625
end tell
```

---

**Get device information**

This example prints some basic information for every currently available device, such as the name or the version number.

``` applescript
tell application "LocationSimulator"
    repeat with mydevice in every device
        set |id| to id of mydevice
        set |name| to name of mydevice
        set product to productName of mydevice
        set |version| to productVersion of mydevice
        set isSim to simulator of mydevice

        log |id| & " : " & |name| & " : " & product & " : " & |version| & " : " & isSim
        -- F0218413-D540-4EA6-A391-C59660EDD625 : iPhone SE (3rd generation) : iPhone OS : 15.4 : true
    end repeat
end tell
```

---

**Relocate device simulation**

This example relocates every connected real iOS device with the same semantic operation used by the map API. Relocation discards a route and leaves playback paused; reset clears the simulation. Before spoofing a real iOS device, make sure its *DeveloperDiskImage* is uploaded by calling `pair`. This requires *LocationSimulator* to already have a valid image for the device and iOS version; no automatic download is performed by the command.

``` applescript
tell application "LocationSimulator"
    repeat with mydevice in (every device whose simulator is false)
        try
            tell mydevice to pair
        on error errorStr number errorNumber
            log errorStr & " : " & errorNumber
        end try
		
        relocate device mydevice to {20.632784, 18.007621}
        delay 2
        reset device simulation mydevice
    end repeat
end tell
```
