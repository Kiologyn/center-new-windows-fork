# Center New Windows (Fullscreen Aware)

Center new desktop and UWP windows on their monitor. Games can switch to
borderless fullscreen during startup without being moved toward the taskbar.

- **Fullscreen:** leaves monitor-sized windows in place, including when a window
  changes size or moves to another monitor just after opening.
- **Maximized:** keeps Windows in control of maximized windows.
- **Ordinary windows:** keeps the original centering, resize and exclusion settings.

Disable the original Center New Windows before enabling this fork.

## Settings

| Setting | Default |
| --- | --- |
| Fade trick | Off |
| Fade delay | 25 ms |
| Resize | Off |
| Resize width | 1024 px |
| Resize height | 768 px |
| Center dialogs | Off |
| Center UWP windows | On |
| Vertical offset | 0 px |
| Excluded window classes | Empty |
| Excluded processes | Empty |

Based on [Center New Windows 1.0.1.1](https://github.com/ramensoftware/windhawk-mods/blob/387ea84306002fb8b9f58073a4e03cdab2fb5751/mods/center-new-windows.wh.cpp)
by DanIsOnGit (MIT). Fork by Kiologyn (GPL-3.0).

## Requirements

Windhawk on Windows x64. Tested on Windows 11 build 26300.

## Install

1. Install [Windhawk](https://windhawk.net/) and disable Center New Windows.
2. Copy the entire [mod source](center-new-windows-fork.wh.cpp).
3. Choose **Create a new mod** in Windhawk and replace the template with the source.
4. Choose **Compile Mod**, then **Exit editing mode**. Reopen the app to test it.
