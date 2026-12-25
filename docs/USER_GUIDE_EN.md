# mSILENCE: user guide

mSILENCE is a per-app firewall for Mac. You list the applications that must no longer connect, and a network filter cuts them off. Version described: 1.0.1.

## Install

1. You need macOS 14 or later (Apple Silicon or Intel).
2. Download `mSILENCE.zip` from the [Releases page](https://github.com/starbudweiser/mSILENCE/releases/latest), unzip it and move mSILENCE.app to `/Applications`. macOS only activates a system extension from that folder.
3. Open the app and click **Install the network filter**.
4. Turn on mSILENCE in System Settings › General › Login Items & Extensions › Network Extensions.

![First launch, filter not installed](img/empty-en.png)

On first launch, mSILENCE brings in the list of applications blocked in Radio Silence, if there is one. Its license and other settings are not imported, and nothing in it is changed.

## Block an application

![List of blocked applications](img/blocked-en.png)

- Use **Add an application…** or drag and drop onto the list.
- The switch on a row suspends blocking for that application without removing it.
- **Delete** removes it from the list.
- The **Firewall** switch at the top right suspends all blocking and keeps the list.

### What gets cut

- New outgoing connections (TCP and UDP) from the application, its helpers and its child processes.
- The local network (NAS, printer) is cut too. Traffic from the Mac to itself stays allowed.
- Incoming connections are not filtered.
- A connection opened before you blocked the app is not checked again: quit and reopen the application.

The filter stays on when mSILENCE is closed, with no window, no notification and no menu bar icon.

## The monitor

![Network monitor, sample data](img/monitor-en.png)

One row per application: latest destination, number of connections, number cut. **Block** adds the application to the list, **Unblock** turns its switch off. The screen refreshes every two seconds. The log (about 1,500 connections at most) stays in memory on the Mac.

## Settings

![Settings](img/settings-en.png)

- **Turn the network filter off** stops filtering; the extension stays installed.
- **Install updates automatically**: when checked, the app looks for a new version at most once a day. When it is not in the foreground, it installs it and relaunches without taking focus; if you are using it, it offers it to you.
- **Check for Updates…** is also in the app menu.

The interface is available in French, English, Spanish and Italian, following the system language.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| "Approval needed" | Turn mSILENCE on in System Settings, under Network Extensions. |
| The filter does not start | Check that the app is in `/Applications`, then run the installation again. |
| A blocked app still connects | Check the main switch and the app's switch, then reopen the app. |
| Empty monitor | The filter must be on; rows appear when an app connects. |
| Uninstalling | Turn the filter off in Settings, then move the app to the Trash. |

The list is saved in `~/Library/Application Support/mSILENCE/rules.json`.

MIT License, © 2026 Starbudweiser. Provided as is, without warranty.
