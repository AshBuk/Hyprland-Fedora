# Hyprland for Fedora

[![Copr build status](https://copr.fedorainfracloud.org/coprs/ashbuk/Hyprland-Fedora/package/hyprland/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/ashbuk/Hyprland-Fedora/)

**Latest stable Hyprland releases for Fedora, built with modern packaging approach.**

> This is a **personal COPR repository**, not an official Fedora package!  
> Maintained for personal use and provided as-is.

Source: [hyprland-copr.spec](hyprland-copr.spec) compositor and its subpackages,
[xdg-desktop-portal-hyprland.spec](xdg-desktop-portal-hyprland.spec) portal spec.

Follows **hermetic build principles**:

- **Vendored dependencies** — all Hyprland-specific libraries built from pinned versions
- **RPATH isolation** — libraries in `/usr/libexec/hyprland/vendor/`, no `LD_LIBRARY_PATH` hacks
- **Zero ABI mismatches** — Hyprland and its libraries always come from one build
- **Pinned builds** — same versions on every machine

### Why This Repo?

Fedora 44/45 does not ship Hyprland in official repositories. Existing COPRs rely on external package dependencies which can break on version mismatches.

**Technical guarantees:**

- Latest stable Hyprland (updated manually, not auto-tracking git HEAD)
- Clean `dnf repoquery --duplicates` — no parallel-install conflicts

### Quick Start

```bash
# Install
sudo dnf copr enable ashbuk/Hyprland-Fedora
sudo dnf install hyprland

# Wallpaper daemon (optional)
sudo dnf install hyprpaper

# Plugins via hyprpm (optional)
sudo dnf install hyprland-devel
hyprpm update
hyprpm add https://github.com/hyprwm/hyprland-plugins

# Update
sudo dnf upgrade hyprland

# Remove
sudo dnf remove hyprland
sudo dnf copr disable ashbuk/Hyprland-Fedora

# If you used plugins: the scanner, and what hyprpm built (not tracked by dnf)
sudo dnf remove hyprwayland-scanner-devel
sudo rm -rf /var/cache/hyprpm /usr/share/pkgconfig/hyprland.pc
```

![Hyprland 0.57.2 on Fedora 45 with Hyprland-Fedora packages](https://github.com/user-attachments/assets/29477628-c4f1-4666-83ce-1474dc5759a8)

### What's Included

| Package | Description |
|---------|-------------|
| `hyprland` | Dynamic tiling Wayland compositor (`Hyprland`, `hyprctl`, `start-hyprland`) |
| `hyprlock` | Screen lock utility (subpackage, installed with hyprland) |
| `hypridle` | Idle daemon for lock/sleep on inactivity (subpackage, installed with hyprland) |
| `hyprland-guiutils` | Dialogs Hyprland launches: unresponsive app, permission requests, update screen (subpackage, installed with hyprland) |
| `hyprpaper` | Wallpaper daemon with IPC (subpackage, optional) |
| `hyprlauncher` | Application launcher, `SUPER+R` in the default config (subpackage, installed with hyprland) |
| `hyprshutdown` | Closes apps cleanly on exit, `SUPER+M` in the default config (subpackage, installed with hyprland) |
| `xdg-desktop-portal-hyprland` | Portal backend for screen sharing, file dialogs (installed with hyprland) |
| `hyprland-devel` | `hyprpm` plugin manager with headers of the vendored libraries (optional) |
| `hyprwayland-scanner-devel` | Protocol scanner used by `hyprpm`, replaces Fedora's older package |

**Vendored libraries** (in `/usr/libexec/hyprland/vendor/`):

libaquamarine, libhyprlang, libhyprutils, libhyprcursor, libhyprgraphics, libhyprwire, libhyprtoolkit, libhyprlua (Lua 5.5 with `hl_`-prefixed symbols)

## Build Details

- Libraries installed to private prefix (`/usr/libexec/hyprland/vendor/`)
- RPATH set at build time via CMake (not patchelf — avoids ELF corruption)
- System libraries (wayland, mesa, libinput) from Fedora repos

**License: Build specs and scripts** are **[MIT](https://github.com/AshBuk/Hyprland-Fedora?tab=MIT-1-ov-file)**

## Links

- [COPR Repository](https://copr.fedorainfracloud.org/coprs/ashbuk/Hyprland-Fedora/)
- [Upstream Hyprland](https://github.com/hyprwm/Hyprland)
- [Hyprland Wiki](https://wiki.hyprland.org/)
- [Article](https://ashbuk.dev/posts/hyprland-055/)

---

[![Sponsor](https://img.shields.io/badge/Sponsor-💖-pink?style=for-the-badge&logo=github)](https://github.com/sponsors/AshBuk) [![PayPal](https://img.shields.io/badge/PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=R3HZH8DX7SCJG)
