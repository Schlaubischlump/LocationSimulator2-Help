---json
{
  "metadata": {
    "title": ["Direct Device Examples"],
    "summary": ["Use AppleScript to control devices directly through LocationSpoofer without the LocationSimulator UI."],
    "tags": ["AppleScript", "automation", "LocationSpoofer", "device", "headless", "route", "movement"]
  },
  "navigation": {"order": 2},
  "presentation": {"classes": ["applescript-examples"]}
}
---

## List connected devices

LocationSpoofer identifies a device by a kind-prefixed ID so a physical device and Simulator with the same UDID remain distinct.

``` applescript
tell application "LocationSpoofer"
    -- Repeat this block once for every connected device.
    -- AppleScript makes "currentDevice" a reference to each item in the list.
    repeat with currentDevice in every device
        -- "get" asks LocationSpoofer for the actual value of each property.
        -- Without "get", log would display the unresolved property references.
        -- The ¬ character continues this command on the next line.
        set deviceDetails to {get id of currentDevice, get udid of currentDevice, ¬
            get name of currentDevice, get device kind of currentDevice, ¬
            get connection type of currentDevice}

        -- Show the finished list of values in Script Editor's log.
        log deviceDetails
    end repeat
end tell
```

## Pair and relocate physical devices

Pairing and location simulation are separate objects. Capability properties let a script avoid sending an unsupported operation.

``` applescript
tell application "LocationSpoofer"
    -- Check every connected device, one at a time.
    repeat with currentDevice in every device
        -- Simulators do not need to be paired, so only handle physical devices here.
        if device kind of currentDevice is physical device then
            -- Check that the device supports an operation before trying to use it.
            if supports pairing of currentDevice then
                pair device currentDevice
            end if

            if supports location simulation of currentDevice then
                set simulation to location simulation of currentDevice
                -- Coordinates use the order {latitude, longitude}.
                relocate simulation to {20.632784, 18.007621}
                -- Keep the simulated location active for two seconds.
                delay 2
                -- Stop simulating and return the device to its real location.
                reset simulation simulation
            end if
        end if
    end repeat
end tell
```

## Configure one device’s movement

These values belong to one helper simulation. A later global settings change in LocationSimulator may reapply its global movement variation or GPS uncertainty choice.

``` applescript
tell application "LocationSpoofer"
    -- Use the first device in LocationSpoofer's list.
    -- This line produces an error when no device is connected.
    set simulation to location simulation of first device

    -- Configure the simulated movement. A heading of 90 degrees points east.
    set movement type of simulation to cycle
    set heading of simulation to 90
    set speed of simulation to 5.5 -- metres per second

    -- Randomly vary the speed between 90% and 110% of the value above.
    set movement speed variance simulation variance range {0.9, 1.1}

    -- Add a 1–4 metre GPS offset and update it every 0.5–2 seconds.
    configure GPS uncertainty simulation offset range {1.0, 4.0} interval range {0.5, 2.0}

    -- Move the simulated location forward by one step.
    step movement simulation
end tell
```

## Calculate and follow a route

This example asks MapKit for a walking route, moves the first device to the requested starting coordinate, and follows the calculated road or path geometry. Relocating first is important when the device already has a simulated location; otherwise navigation begins there and draws a direct connection to the route's first coordinate. The loop keeps the script waiting until route playback pauses at the destination.

``` applescript
tell application "LocationSpoofer"
    -- Use the location simulation belonging to the first connected device.
    set simulation to location simulation of first device

    -- Route repetition belongs to this device's simulation.
    set route repeat mode of simulation to autoreverse

    -- Give the two coordinates clear names so the starting point can be reused.
    set startCoordinate to {48.1372, 11.5756}
    set destinationCoordinate to {48.1456, 11.5658}

    -- Calculate a walking route. Coordinates are {latitude, longitude}.
    -- The ¬ character continues this command on the next line.
    set routeCoordinates to calculate route from startCoordinate ¬
        to destinationCoordinate movement type walk

    -- First relocate to the requested start, then follow MapKit's route.
    -- Without "relocating to", an existing simulated location is joined to
    -- the first route coordinate by a straight line.
    start navigation simulation route routeCoordinates relocating to startCoordinate

    -- Wait here while LocationSpoofer is actively playing the route.
    -- A completed route remains selected, but its playback state becomes paused.
    -- The short delay prevents the script from checking continuously.
    repeat while playback state of simulation is playback playing
        delay 0.5
    end repeat

    -- Clear only the accumulated distance; keep the finished route and location.
    reset traveled distance simulation
end tell
```

## Use storage and GPX utilities

This example demonstrates two independent utilities. The first part opens a named in-memory storage container, stores and reads a run-count value, and records whether the key was new. The second part loads a GPX file, reads its routes, and closes the document; it inspects the file but does not start navigation.

``` applescript
tell application "LocationSpoofer"
	-- Open a named storage area shared by scripts while LocationSpoofer is running.
	-- Its contents are discarded when LocationSpoofer quits.
	set scriptState to open storage name "My Script"
	
	-- "wasNew" is true if "run count" did not exist before this command.
	set wasNew to store scriptState key "run count" value 1
	
	-- Read the stored value. Use 0 if the key cannot be found.
	set runCount to read scriptState key "run count" default 0
	
	-- Replace this example path with the full path to your own GPX file.
	set gpxDocument to load gpx file (POSIX file "/Users/David/Downloads/dummy_all_gpx_types.gpx")
	
	-- Read the routes from the file. This does not start navigation.
	set importedRoutes to routes of gpxDocument
	repeat with myRoute in importedRoutes
		repeat with myRoutePoint in every route point of myRoute
			log {get latitude of myRoutePoint, get longitude of myRoutePoint}
		end repeat
	end repeat
	-- Release the loaded GPX document when it is no longer needed.
	close gpx gpxDocument
end tell
```

## Install a Cryptex developer image

Pass the four Cryptex asset files and their build manifest explicitly. Replace
the example paths with your own files; Apple Restore asset filenames may differ
from the normalized download names shown here. Keep the physical device connected and enable Developer Mode before
running the script. This example selects the first physical device; use its ID
instead when several devices are connected.

``` applescript
tell application "LocationSpoofer"
    set targetDevice to first device whose device kind is physical device
    pair device targetDevice
    if developer mode enabled of targetDevice is false then
        error "Enable Developer Mode on the device before installing the image."
    end if

    -- Reuse a developer image already installed on the device.
    if developer image mounted of targetDevice is false then
        mount cryptex developer image targetDevice ¬
            image (POSIX file "/path/to/Image.dmg") ¬
            trust cache (POSIX file "/path/to/Image.dmg.trustcache") ¬
            cryptex info (POSIX file "/path/to/Image.dmg.cryptex_info") ¬
            root hash (POSIX file "/path/to/Image.dmg.root_hash") ¬
            build manifest (POSIX file "/path/to/BuildManifest.plist")
    end if
    log (get developer image mounted of targetDevice)
end tell
```

The command validates the bundle, obtains the device-specific signing ticket,
and installs the DDI through the device’s Cryptex service. It requires that
service to be available; it does not convert a Personalized bundle into Cryptex.
The normalized download contains `BuildManifest.plist`, `Image.dmg`,
`Image.dmg.trustcache`, `Image.dmg.cryptex_info`, and `Image.dmg.root_hash`.

`developer image mounted` recognizes both modern installation mechanisms.
`unmount developer image targetDevice` removes the active developer image
through the appropriate service; it does not delete downloaded library files.
The example reuses an existing image rather than replacing it. To deliberately
replace it, remove it first and then run the installation command with a
complete compatible bundle.

LocationSimulator’s AppleScript dictionary controls its visible UI. Direct
image installation belongs to LocationSpoofer. See [Prepare a physical
device](../order-1-get-started/topic-2-developerdiskimage.html) for automatic setup.
