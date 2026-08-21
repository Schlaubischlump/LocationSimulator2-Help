---json
{
  "metadata": {
    "title": ["UI Examples"],
    "summary": ["Use AppleScript to automate LocationSimulator windows, map controls, navigation, and preferences."],
    "tags": ["AppleScript", "automation", "LocationSimulator", "window", "map", "navigation", "preferences"]
  },
  "navigation": {"order": 1},
  "presentation": {"classes": ["applescript-examples"]}
}
---

## Toggle the sidebar and select a device

The `device` objects in LocationSimulator are the devices currently displayed by its sidebar.

``` applescript
tell application "LocationSimulator"
    -- Use the first open LocationSimulator window.
    set win to first window

    -- Reverse the current sidebar state: open it if closed, or close it if open.
    set sidebar is collapsed of win to not (sidebar is collapsed of win)

    -- Avoid asking for the first device when the list is empty.
    if (count devices) > 0 then
        set selected device of win to first device
    else
        clear device selection win
    end if
end tell
```

## Operate the visible movement controls

Speed on a LocationSimulator window is expressed in kilometres per hour. These setters use the same controller paths as the visible movement controls.

``` applescript
tell application "LocationSimulator"
    -- Use the first open LocationSimulator window.
    set win to first window

    -- Choose cycling and set the visible speed control to 18 km/h.
    set movement type of win to cycle
    set speed of win to 18

    -- The following commands operate the map shown in that window.
    tell map view of win
        -- Face east and move the simulated location forward by one step.
        set heading to 90
        step movement

        -- Centre the map on the simulated location, then zoom in.
        focus simulated location
        zoom map by 0.5
    end tell
end tell
```

## Relocate or choose a map action

`relocate` moves immediately without presenting UI. `request relocate` presents the same Teleport-or-Navigate actions as a long press on the map; choosing Set Location then respects the confirmation preference.

``` applescript
tell application "LocationSimulator"
    tell map view of first window
        -- Coordinates use the order {latitude, longitude}.
        request relocate to {37.3305976, -122.0265794}

        -- Leave the simulated location active for two seconds.
        delay 2

        -- Stop location simulation and return to the device's real location.
        reset simulation
    end tell
end tell
```

## Match the selected device in LocationSpoofer

LocationSimulator exposes a read-only description of the device represented by a map. AppleScript object references remain owned by the application that returned them, so use the device’s kind-prefixed `id` to resolve the same logical device in LocationSpoofer. Do not match only by `udid`: a physical device and Simulator can have the same UDID.

This example also calculates a route in LocationSpoofer and passes the resulting coordinate list to the visible map’s navigation action.

``` applescript
tell application "LocationSimulator"
    -- Remember the visible map, its selected device ID, and the simulated start.
    set win to first window
    set myMap to map view of win

    tell myMap
        set selectedDeviceID to id of selected device
        set startCoordinate to anchor location

        -- Autoreverse is a visible map control in LocationSimulator.
        set navigate back automatically to false
    end tell
end tell

tell application "LocationSpoofer"
    -- Resolve a LocationSpoofer-owned device reference using the shared ID.
    if not (exists device id selectedDeviceID) then
        error "The selected LocationSimulator device is unavailable in LocationSpoofer."
    end if
    set myDevice to device id selectedDeviceID

    if not (supports location simulation of myDevice) then
        error "The selected device does not support location simulation."
    end if
    set mySimulation to location simulation of myDevice

    -- Configure per-device options that LocationSimulator does not expose.
    set movement speed variance mySimulation variance range {0.9, 1.1}
    configure GPS uncertainty mySimulation offset range {1.0, 4.0} ¬
        interval range {0.5, 2.0}

    -- Ask LocationSpoofer to calculate a walking route.
    -- The ¬ character continues this command on the next line.
    set routeCoordinates to calculate route from startCoordinate ¬
        to {37.3345976, -122.0265794} movement type walk

end tell

tell application "LocationSimulator"
    tell myMap
        -- Display and begin following the calculated route on the visible map.
        start navigation route routeCoordinates
    end tell
end tell
```

## Read displayed simulation state

The map projections are read-only in LocationSimulator. They describe the state currently displayed by the UI and are useful for polling asynchronous operations.

``` applescript
tell application "LocationSimulator"
    tell map view of first window
        -- Group related values into lists so they are easier to inspect.
        set movementState to {movement trajectory, playback state, GPS uncertainty enabled}
        set locations to {reported location, anchor location}
        set routeState to {route coordinate index, route coordinate count, route progress}

        -- The ¬ character continues this command on the next line.
        set runtimeState to {scheduled activity, location change in progress, ¬
            can play movement, can step movement, last event id, shows user alert}

        -- Show all four lists in Script Editor's Result area.
        return {movementState, locations, routeState, runtimeState}
    end tell
end tell
```

## Reset displayed traveled distance

Resetting the counter does not change the simulated location, route, playback state, heading, or speed.

``` applescript
tell application "LocationSimulator"
    reset traveled distance (map view of first window)
end tell
```

## Change global preferences

Global movement variation and GPS uncertainty settings are intentionally authoritative. Applying them may override device-specific values previously configured through LocationSpoofer.

``` applescript
tell application "LocationSimulator"
    -- Match the app's colours to the current macOS appearance.
    set appearance to system appearance

    -- Ask for confirmation before changing a device's location.
    set confirm teleportation to true

    -- Enable more natural movement and GPS variation.
    set vary movement speed to true
    set simulate GPS uncertainty to true
    set movement control behavior to natural controls
    set movement speed unit to kilometres per hour

    -- Focus the map when choosing a search result and use the hybrid map style.
    set search result behavior to focus map
    set default map type to hybrid
end tell
```
