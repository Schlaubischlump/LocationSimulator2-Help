---
title: UI Examples
group: AppleScript
order: 1
---

**Toggle the sidebar**

This example toggles the visibility of the sidebar of the window.

``` applescript
tell application "LocationSimulator"
    set win to first window
    set isCollapsed to sidebar is collapsed of win
    tell win to set sidebar is collapsed to (not isCollapsed)
end tell
```

---

**Select a device**

This example selects the first device in the sidebar of the window.

``` applescript
tell application "LocationSimulator"
    set win to first window
    set myDevice to first device
    tell win to set selected device to myDevice
end tell
```

---

**Change device location**

This example relocates the selected map. Relocation sets both the reported and stable anchor locations, discards any route, and leaves playback paused. After two seconds, `reset simulation` restores the device's real location.

``` applescript
tell application "LocationSimulator"
    set win to first window
    set myMap to map view of win
    tell myMap
        -- {latitude, longitude}
        relocate to {37.3305976, -122.0265794}
        delay 2.0
        reset simulation
    end tell
end tell
```

**Step heading movement**

This example changes the heading and advances the paused heading trajectory exactly once.

``` applescript
on stepInDirection(direction)
    tell application "LocationSimulator"
        set myMap to map view of first window
        tell myMap
            if direction is "up" then
                set heading to 0
            else if direction is "left" then
                set heading to 270
            else if direction is "down" then
                set heading to 180
            else if direction is "right" then
                set heading to 90
            end if

            step movement
        end tell
    end tell
end stepInDirection
...

my stepInDirection("left")
```

**Control playback**

Trajectory and playback are independent. This example explicitly pauses running playback or starts paused playback without changing the installed trajectory.

``` applescript
tell application "LocationSimulator"
    set myMap to map view of first window
    tell myMap
        if playback state is playback playing then
            pause movement
        else
            play movement
        end if
    end tell
end tell
```

**Navigation**

The following example calculates a route from the stable anchor, installs it, and waits until the route is discarded after completion. Pausing and resuming playback never discards the route.

``` applescript
set destination to {37.3345976, -122.0265794}

on toggleAutoFocus()
    tell application "LocationSimulator"
        set myMap to map view of first window
        tell myMap
            set isAutoFocusing to focus automatically
            set focus automatically to (not isAutoFocusing)
        end tell
    end tell
end toggleAutoFocus

tell application "LocationSimulator"
    set myMap to map view of first window
    tell myMap
        -- toggle the auto focus on and off to zoom in
        my toggleAutoFocus()
        set myRoute to calculate route from anchor location to destination
        start navigation route myRoute
        my toggleAutoFocus()

        -- wait until we followed the route to the end
        -- if auto reverse is on this is an endless loop
        repeat while movement trajectory is route trajectory
            delay 1.0
        end repeat
    end tell
end tell
```

**Relocate and start a route atomically**

Passing `relocating to` installs the route and relocates to its first coordinate as one state transition. This is useful for deterministic automation because no intermediate heading state is observable.

``` applescript
set routeCoordinates to {{37.3305976, -122.0265794}, {37.3315976, -122.0265794}, {37.3325976, -122.0265794}}

tell application "LocationSimulator"
    set myMap to map view of first window
    tell myMap
        start navigation route routeCoordinates relocating to first item of routeCoordinates
        repeat while movement trajectory is route trajectory
            delay 0.25
        end repeat
    end tell
end tell
```

**Inspect and test every movement dimension**

The map exposes trajectory, playback, GPS uncertainty, scheduler activity, both location projections, route progress, command capabilities, and the last applied event. Tests can poll these properties without screenshots.

``` applescript
tell application "LocationSimulator"
    set myMap to map view of first window
    tell myMap
        set GPS uncertainty enabled to true
        set movementState to {movement trajectory, playback state, GPS uncertainty enabled}
        set locations to {reported location, anchor location}
        set routeState to {route coordinate index, route coordinate count, route progress}
        set runtimeState to {scheduled activity, location change in progress, can play movement, can step movement, last event id}
        return {movementState, locations, routeState, runtimeState}
    end tell
end tell
```
