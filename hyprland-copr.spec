# Copyright (c) 2025 Asher Buk
# SPDX-License-Identifier: MIT
# https://copr.fedorainfracloud.org/coprs/ashbuk/Hyprland-Fedora/

# =============================================================================
# Version definitions (single source of truth)
# =============================================================================
%global hyprland_version        0.57.2
%global hyprland_release        4
# Commit of the release tag, reported by hyprctl version
%global hyprland_commit         11cbc6c577b84ffb1edf4df3fc5b6128c3ae6947
%global hyprland_protocols_ver  0.8.0
%global hyprwayland_scanner_ver 0.4.6
%global hyprutils_ver           0.14.3
%global hyprlang_ver            0.6.8
%global hyprcursor_ver          0.1.14
%global hyprgraphics_ver        0.6.0
%global aquamarine_ver          0.16.0
%global hyprwire_ver            0.3.1
%global glaze_ver               7.2.0
%global hyprtoolkit_ver         0.6.0
# Lua 5.5 (Hyprland requires >= 5.5, Fedora 44 ships 5.4)
%global lua_ver                 5.5.1
# Subpackage versions. Their Release embeds the hyprland build they link against,
# so every hyprland rebuild also ships rebuilt subpackages.
%global hyprlock_version        0.9.7
%global hyprlock_release        1
%global hypridle_version        0.1.8
%global hypridle_release        2
%global guiutils_version        0.2.2
%global guiutils_release        1
%global hyprpaper_version       0.8.5
%global hyprpaper_release       1
%global hyprlauncher_version    0.1.7
%global hyprlauncher_release    1
%global hyprshutdown_version    0.1.2
%global hyprshutdown_release    1

# Release on our GitHub mirror hosting udis86 and glaze
%global build_assets_release    v0.54-fedora

# Vendored Hyprland libraries are private (/usr/libexec/hyprland/vendor/, reached via RUNPATH):
# don't advertise their sonames to the system, and don't require them from it.
# ABI pairing is expressed with hyprland-vendor(<lib>) = <version> provides instead.
%global __provides_exclude_from ^%{_libexecdir}/%{name}/vendor/.*$
%global __requires_exclude ^lib(aquamarine|hypr[a-z]+)\\.so

Name:           hyprland
Version:        %{hyprland_version}
Release:        %{hyprland_release}%{?dist}
Summary:        Dynamic tiling Wayland compositor
# hyprlang: LGPL-3.0-only; udis86: BSD-2-Clause; Lua, glaze: MIT
License:        BSD-3-Clause AND BSD-2-Clause AND LGPL-3.0-only AND MIT
URL:            https://github.com/hyprwm/Hyprland

# Main source
Source0:        https://github.com/hyprwm/Hyprland/archive/refs/tags/v%{hyprland_version}.tar.gz#/%{name}-%{hyprland_version}.tar.gz

# Hyprland pinned deps (vendored, fixed versions)
Source10:       https://github.com/hyprwm/hyprland-protocols/archive/refs/tags/v%{hyprland_protocols_ver}.tar.gz#/hyprland-protocols-%{hyprland_protocols_ver}.tar.gz
# udis86 submodule (not in the GitHub tarball), patched for Python 3.x, with CMakeLists.txt
Source11:       https://github.com/AshBuk/Hyprland-Fedora/releases/download/%{build_assets_release}/udis86-hyprland.tar.gz
Source20:      https://github.com/hyprwm/hyprwayland-scanner/archive/refs/tags/v%{hyprwayland_scanner_ver}.tar.gz#/hyprwayland-scanner-%{hyprwayland_scanner_ver}.tar.gz
Source21:       https://github.com/hyprwm/hyprutils/archive/refs/tags/v%{hyprutils_ver}.tar.gz#/hyprutils-%{hyprutils_ver}.tar.gz
Source22:       https://github.com/hyprwm/hyprlang/archive/refs/tags/v%{hyprlang_ver}.tar.gz#/hyprlang-%{hyprlang_ver}.tar.gz
Source23:       https://github.com/hyprwm/hyprcursor/archive/refs/tags/v%{hyprcursor_ver}.tar.gz#/hyprcursor-%{hyprcursor_ver}.tar.gz
Source24:       https://github.com/hyprwm/hyprgraphics/archive/refs/tags/v%{hyprgraphics_ver}.tar.gz#/hyprgraphics-%{hyprgraphics_ver}.tar.gz
Source25:       https://github.com/hyprwm/aquamarine/archive/refs/tags/v%{aquamarine_ver}.tar.gz#/aquamarine-%{aquamarine_ver}.tar.gz
Source26:       https://github.com/hyprwm/hyprwire/archive/refs/tags/v%{hyprwire_ver}.tar.gz#/hyprwire-%{hyprwire_ver}.tar.gz
Source27:       https://www.lua.org/ftp/lua-%{lua_ver}.tar.gz
# hyprtoolkit: not used by Hyprland itself, shipped for xdg-desktop-portal-hyprland's picker
Source28:       https://github.com/hyprwm/hyprtoolkit/archive/refs/tags/v%{hyprtoolkit_ver}.tar.gz#/hyprtoolkit-%{hyprtoolkit_ver}.tar.gz

# glaze JSON library (for start-hyprland, mock chroot has no network for FetchContent)
# Using our release mirror to ensure availability
Source30:       https://github.com/AshBuk/Hyprland-Fedora/releases/download/%{build_assets_release}/glaze-%{glaze_ver}.tar.gz

# Subpackage sources
Source40:       https://github.com/hyprwm/hyprlock/archive/refs/tags/v%{hyprlock_version}.tar.gz#/hyprlock-%{hyprlock_version}.tar.gz
Source41:       https://github.com/hyprwm/hypridle/archive/refs/tags/v%{hypridle_version}.tar.gz#/hypridle-%{hypridle_version}.tar.gz
Source42:       https://github.com/hyprwm/hyprland-guiutils/archive/refs/tags/v%{guiutils_version}.tar.gz#/hyprland-guiutils-%{guiutils_version}.tar.gz
Source43:       https://github.com/hyprwm/hyprpaper/archive/refs/tags/v%{hyprpaper_version}.tar.gz#/hyprpaper-%{hyprpaper_version}.tar.gz
Source44:       https://github.com/hyprwm/hyprlauncher/archive/refs/tags/v%{hyprlauncher_version}.tar.gz#/hyprlauncher-%{hyprlauncher_version}.tar.gz
Source45:       https://github.com/hyprwm/hyprshutdown/archive/refs/tags/v%{hyprshutdown_version}.tar.gz#/hyprshutdown-%{hyprshutdown_version}.tar.gz

# Build dependencies
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconf-pkg-config
BuildRequires:  python3

# Library dependencies (system)
BuildRequires:  cairo-devel
BuildRequires:  glslang-devel
BuildRequires:  hwdata
BuildRequires:  libdisplay-info-devel
BuildRequires:  libdrm-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  mesa-libEGL-devel
BuildRequires:  libglvnd-devel
BuildRequires:  libglvnd-gles
BuildRequires:  libinput-devel >= 1.29
# libeis for input-capture protocol
BuildRequires:  libeis-devel
# readline for hyprctl Lua REPL
BuildRequires:  readline-devel
BuildRequires:  lcms2-devel
BuildRequires:  libjxl-devel
BuildRequires:  libwebp-devel
BuildRequires:  libxcb-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  pango-devel
BuildRequires:  pixman-devel
BuildRequires:  pugixml-devel
BuildRequires:  re2-devel
BuildRequires:  scdoc
BuildRequires:  libseat-devel
BuildRequires:  systemd-devel
BuildRequires:  tomlplusplus-devel
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel >= 1.35
BuildRequires:  libzip-devel
BuildRequires:  librsvg2-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libpng-devel
BuildRequires:  file-devel
BuildRequires:  xcb-util-errors-devel
BuildRequires:  xcb-util-wm-devel
BuildRequires:  xorg-x11-server-Xwayland
BuildRequires:  glib2-devel
BuildRequires:  libuuid-devel
# libffi for hyprwire
BuildRequires:  libffi-devel
# muparser for math expressions in config
BuildRequires:  muParser-devel
# libcanberra for bell sounds
BuildRequires:  libcanberra-devel
# iniparser, abseil for hyprtoolkit
BuildRequires:  iniparser-devel
BuildRequires:  abseil-cpp-devel
# Subpackage deps (hyprlock: PAM auth); D-Bus IPC for hyprlock and hypridle
BuildRequires:  pam-devel
BuildRequires:  sdbus-cpp-devel >= 2.0.0
# hyprlauncher: font lookup, Unicode handling, calculator
BuildRequires:  fontconfig-devel
BuildRequires:  libicu-devel
BuildRequires:  libqalculate-devel

# Runtime deps invisible to automatic soname Requires (linked libraries are added by RPM)
# hwdata: PNP/PCI ID databases read by aquamarine; Xwayland: spawned for X11 clients
Requires:       hwdata
Requires:       xorg-x11-server-Xwayland
# Vendored library versions, for packages linked against them via RUNPATH
Provides:       hyprland-vendor(aquamarine) = %{aquamarine_ver}
Provides:       hyprland-vendor(hyprcursor) = %{hyprcursor_ver}
Provides:       hyprland-vendor(hyprgraphics) = %{hyprgraphics_ver}
Provides:       hyprland-vendor(hyprlang) = %{hyprlang_ver}
Provides:       hyprland-vendor(hyprtoolkit) = %{hyprtoolkit_ver}
Provides:       hyprland-vendor(hyprutils) = %{hyprutils_ver}
Provides:       hyprland-vendor(hyprwire) = %{hyprwire_ver}
# Subpackages (installed by default via weak deps, removable individually)
Recommends:     hyprlock
Recommends:     hypridle
Recommends:     hyprland-guiutils
Recommends:     hyprlauncher
Recommends:     hyprshutdown
Recommends:     xdg-desktop-portal-hyprland
# Session manager for the hyprland-uwsm.desktop session
Suggests:       uwsm

%description
Hyprland is a dynamic tiling Wayland compositor with modern Wayland features,
high customizability, IPC and visual effects.

This is a COPR build for Fedora, with hyprlock, hypridle, hyprland-guiutils,
hyprpaper, hyprlauncher and hyprshutdown as subpackages.
Pinned Hyprland dependencies are built from fixed-version sources and installed
into a private vendor prefix to avoid polluting system /usr/lib64.

# -----------------------------------------------------------------------------
# Subpackage: hyprlock
# -----------------------------------------------------------------------------
%package -n hyprlock
Version:        %{hyprlock_version}
Release:        %{hyprlock_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Hyprland screen lock utility
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}
Requires:       pam

%description -n hyprlock
hyprlock is a screen lock utility for Hyprland. It uses the ext-session-lock
Wayland protocol for secure screen locking, supports PAM authentication,
and provides a customizable lock screen with widgets and effects.

# -----------------------------------------------------------------------------
# Subpackage: hypridle
# -----------------------------------------------------------------------------
%package -n hypridle
Version:        %{hypridle_version}
Release:        %{hypridle_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Hyprland idle daemon
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}

%description -n hypridle
hypridle is Hyprland's idle daemon. It monitors user activity and triggers
actions on inactivity timeouts, such as locking the screen, turning off
the display, or suspending the system.

# -----------------------------------------------------------------------------
# Subpackage: hyprland-guiutils
# -----------------------------------------------------------------------------
%package -n hyprland-guiutils
Version:        %{guiutils_version}
Release:        %{guiutils_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        GUI utilities launched by Hyprland
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}

%description -n hyprland-guiutils
hyprland-guiutils provides the dialogs and screens Hyprland launches itself:
the prompt for unresponsive apps and permission requests, the update, welcome
and donation screens, and the hyprland-run launcher.

# -----------------------------------------------------------------------------
# Subpackage: hyprpaper
# -----------------------------------------------------------------------------
%package -n hyprpaper
Version:        %{hyprpaper_version}
Release:        %{hyprpaper_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Hyprland wallpaper daemon
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}

%description -n hyprpaper
hyprpaper is Hyprland's wallpaper daemon. It sets a wallpaper per monitor
and changes wallpapers at runtime over IPC.

# -----------------------------------------------------------------------------
# Subpackage: hyprlauncher
# -----------------------------------------------------------------------------
%package -n hyprlauncher
Version:        %{hyprlauncher_version}
Release:        %{hyprlauncher_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Hyprland application launcher
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}

%description -n hyprlauncher
hyprlauncher is Hyprland's application launcher and picker, bound to
SUPER+R in the default config. It also evaluates math expressions.

# -----------------------------------------------------------------------------
# Subpackage: hyprshutdown
# -----------------------------------------------------------------------------
%package -n hyprshutdown
Version:        %{hyprshutdown_version}
Release:        %{hyprshutdown_release}.%{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Graceful Hyprland session exit
License:        BSD-3-Clause
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}

%description -n hyprshutdown
hyprshutdown closes applications cleanly before exiting Hyprland, bound to
SUPER+M in the default config.

# -----------------------------------------------------------------------------
# Subpackage: hyprland-devel
# -----------------------------------------------------------------------------
%package devel
Summary:        Plugin manager and development files for Hyprland plugins
Requires:       hyprland%{?_isa} = %{hyprland_version}-%{hyprland_release}%{?dist}
# Protocol headers for plugins must come from the scanner Hyprland was built with
Requires:       hyprwayland-scanner-devel = %{hyprwayland_scanner_ver}-%{hyprland_version}.%{hyprland_release}%{?dist}
# Tools hyprpm runs to configure Hyprland headers and build plugins
Requires:       cmake
Requires:       cpio
Requires:       gcc-c++
Requires:       git-core
Requires:       make
Requires:       pkgconf-pkg-config
# System libraries required by Hyprland's CMake and by the vendored .pc files
Requires:       cairo-devel
Requires:       file-devel
Requires:       glib2-devel
Requires:       glslang-devel
Requires:       hwdata-devel
Requires:       lcms2-devel
Requires:       libcanberra-devel
Requires:       libdisplay-info-devel
Requires:       libdrm-devel
Requires:       libeis-devel
Requires:       libffi-devel
Requires:       libglvnd-devel
Requires:       libglvnd-gles
Requires:       libinput-devel >= 1.29
Requires:       libjpeg-turbo-devel
Requires:       libjxl-devel
Requires:       libpng-devel
Requires:       librsvg2-devel
Requires:       libseat-devel
Requires:       libuuid-devel
Requires:       libwebp-devel
Requires:       libXcursor-devel
Requires:       libxcb-devel
Requires:       libxkbcommon-devel
Requires:       libzip-devel
Requires:       mesa-libEGL-devel
Requires:       mesa-libgbm-devel
Requires:       muParser-devel
Requires:       pango-devel
Requires:       pixman-devel
Requires:       pugixml-devel
Requires:       re2-devel
Requires:       readline-devel
Requires:       systemd-devel
Requires:       tomlplusplus-devel
Requires:       wayland-devel
Requires:       wayland-protocols-devel >= 1.35
Requires:       xcb-util-errors-devel
Requires:       xcb-util-wm-devel

%description devel
hyprpm, the Hyprland plugin manager, with the headers, pkg-config and CMake
files of the vendored Hyprland libraries it needs to build plugins.

# -----------------------------------------------------------------------------
# Subpackage: hyprwayland-scanner-devel
# -----------------------------------------------------------------------------
# Installed system-wide: hyprpm generates protocol headers under sudo, whose PATH
# skips the vendor prefix. Same name as Fedora's package, so it upgrades it.
%package -n hyprwayland-scanner-devel
Version:        %{hyprwayland_scanner_ver}
Release:        %{hyprland_version}.%{hyprland_release}%{?dist}
Summary:        Hyprland Wayland protocol scanner
License:        BSD-3-Clause

%description -n hyprwayland-scanner-devel
hyprwayland-scanner generates C++ implementations of Wayland protocols
for Hyprland and its plugins.

%prep
%autosetup -n Hyprland-%{hyprland_version}

# udis86 submodule (not in the GitHub tarball)
rm -rf subprojects/udis86
tar -xzf %{SOURCE11} -C subprojects

# Unpack vendored deps in top build dir
tar -xzf %{SOURCE10}
tar -xzf %{SOURCE20}
tar -xzf %{SOURCE21}
tar -xzf %{SOURCE22}
tar -xzf %{SOURCE23}
tar -xzf %{SOURCE24}
tar -xzf %{SOURCE25}
tar -xzf %{SOURCE26}
tar -xzf %{SOURCE27}
tar -xzf %{SOURCE28}

# Unpack glaze (for start-hyprland, mock chroot has no network for FetchContent)
tar -xzf %{SOURCE30}

# Unpack subpackage sources
tar -xzf %{SOURCE40}
tar -xzf %{SOURCE41}
tar -xzf %{SOURCE42}
tar -xzf %{SOURCE43}
tar -xzf %{SOURCE44}
tar -xzf %{SOURCE45}

# Licenses of the vendored code shipped in the package (Lua keeps its own in lua.h)
mkdir licenses
for lib in aquamarine glaze hyprcursor hyprgraphics hyprland-protocols hyprlang hyprtoolkit hyprutils hyprwire; do
  cp $lib-[0-9]*/LICENSE licenses/LICENSE.$lib
done
cp subprojects/udis86/LICENSE licenses/LICENSE.udis86
sed -n '/^\* Copyright/,/^\*\*\*/p' lua-%{lua_ver}/src/lua.h > licenses/LICENSE.lua

%build
# hwdata.pc for pkg-config consumers
mkdir -p pkgconfig
cat > pkgconfig/hwdata.pc << 'EOF'
prefix=/usr
datarootdir=${prefix}/share
pkgdatadir=${datarootdir}/hwdata

Name: hwdata
Description: Hardware identification databases
Version: 0.385
EOF

VENDOR_PREFIX="$(pwd)/vendor"
export PATH="$VENDOR_PREFIX/bin:$PATH"
export PKG_CONFIG_PATH="$VENDOR_PREFIX/lib64/pkgconfig:$VENDOR_PREFIX/share/pkgconfig:$(pwd)/pkgconfig:%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CMAKE_PREFIX_PATH="$VENDOR_PREFIX"
VENDOR_RPATH='%{_libexecdir}/hyprland/vendor/lib64'

# OpenGL/GLES3/EGL detection: CMake FindOpenGL needs explicit hints for libglvnd on Fedora
# libglvnd provides libGLESv2.so (GLES2/3), libEGL.so, and libOpenGL.so
GL_FLAGS="-DOpenGL_GL_PREFERENCE=GLVND \
  -DOPENGL_opengl_LIBRARY=%{_libdir}/libOpenGL.so \
  -DOPENGL_gles3_LIBRARY=%{_libdir}/libGLESv2.so \
  -DOPENGL_GLES3_INCLUDE_DIR=/usr/include \
  -DOPENGL_egl_LIBRARY=%{_libdir}/libEGL.so \
  -DOPENGL_EGL_INCLUDE_DIR=/usr/include \
  -DOPENGL_INCLUDE_DIR=/usr/include"

# 1) hyprwayland-scanner (build tool) and hypr* libraries, in dependency order
# (hyprwire: IPC library + scanner for hyprctl)
# Vendored libs need their own RUNPATH: a binary's RUNPATH doesn't cover the deps of its libraries.
# CMake writes it on install; build-time RPATH would break linking tools inside these projects.
for dep in hyprwayland-scanner-%{hyprwayland_scanner_ver} hyprutils-%{hyprutils_ver} hyprlang-%{hyprlang_ver} \
           hyprcursor-%{hyprcursor_ver} hyprgraphics-%{hyprgraphics_ver} hyprwire-%{hyprwire_ver}; do
  pushd $dep
  cmake -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$VENDOR_PREFIX" \
    -DCMAKE_INSTALL_LIBDIR=lib64 -DBUILD_TESTING=OFF -DCMAKE_INSTALL_RPATH="$VENDOR_RPATH"
  cmake --build build --parallel %{_smp_build_ncpus}
  cmake --install build
  popd
done

# 2) aquamarine, hyprtoolkit (for the portal's share picker)
for dep in aquamarine-%{aquamarine_ver} hyprtoolkit-%{hyprtoolkit_ver}; do
  pushd $dep
  cmake -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$VENDOR_PREFIX" \
    -DCMAKE_INSTALL_LIBDIR=lib64 -DBUILD_TESTING=OFF -DCMAKE_INSTALL_RPATH="$VENDOR_RPATH" \
    $GL_FLAGS
  cmake --build build --parallel %{_smp_build_ncpus}
  cmake --install build
  popd
done

# 3) hyprland-protocols
pushd hyprland-protocols-%{hyprland_protocols_ver}
cmake -B build -DCMAKE_INSTALL_PREFIX="$VENDOR_PREFIX"
cmake --install build
popd

# 4) glaze (header-only JSON library, install to vendor prefix for find_package)
pushd glaze-%{glaze_ver}
cmake -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$VENDOR_PREFIX" \
  -Dglaze_DEVELOPER_MODE=OFF -DBUILD_TESTING=OFF
cmake --install build
popd

# 5) Lua 5.5 as private shared libhyprlua, its API renamed to hl_lua_* through luaconf.h.
# Plugins call Hyprland's Lua, and libinput loads the system Lua (5.4 on Fedora 44) into the
# same process: with the original names one of them would bind to the other's functions.
pushd lua-%{lua_ver}
make MYCFLAGS="-fPIC" linux %{?_smp_mflags}
nm -g --defined-only src/liblua.a | awk '$3 ~ /^(lua_|luaL_|luaopen_)/ {print "#define " $3 " hl_" $3}' | sort -u > hl-rename.h
sed -i '/^#define luaconf_h/r hl-rename.h' src/luaconf.h
make clean
make MYCFLAGS="-fPIC" linux %{?_smp_mflags}
if nm -g --defined-only src/liblua.a | grep -q ' lua_getfield$'; then echo "Lua API not renamed"; exit 1; fi
gcc %{build_ldflags} -shared -Wl,-soname,libhyprlua.so.5.5 -o libhyprlua.so.%{lua_ver} \
  -Wl,--whole-archive src/liblua.a -Wl,--no-whole-archive -lm
make install INSTALL_TOP="$VENDOR_PREFIX" INSTALL_LIB="$VENDOR_PREFIX/lib64"
rm "$VENDOR_PREFIX/lib64/liblua.a"
install -m755 libhyprlua.so.%{lua_ver} "$VENDOR_PREFIX/lib64/"
ln -s libhyprlua.so.%{lua_ver} "$VENDOR_PREFIX/lib64/libhyprlua.so.5.5"
ln -s libhyprlua.so.5.5 "$VENDOR_PREFIX/lib64/libhyprlua.so"
mkdir -p "$VENDOR_PREFIX/lib64/pkgconfig"
cat > "$VENDOR_PREFIX/lib64/pkgconfig/lua5.5.pc" << EOF
Name: Lua
Description: An Extensible Extension Language
Version: %{lua_ver}
Libs: -L$VENDOR_PREFIX/lib64 -lhyprlua
Cflags: -I$VENDOR_PREFIX/include
EOF
popd

# 6) Hyprland, including start-hyprland (add_subdirectory)
# BUILD_TESTING off: hyprtester's plugin Makefile doesn't support vendored deps
# RPATH set at build time: patchelf corrupts the ELF program headers
# Add vendor include path for glaze headers (start-hyprland uses direct #include, not find_package)
# Hyprland CMakeLists reads these env vars and falls back to "unknown" otherwise (tarball has no .git)
# No GIT_BRANCH: on "main" hyprpm shallow-clones main only, and release tags may sit on a release branch
export GIT_TAG="v%{hyprland_version}"
export GIT_COMMIT_HASH="%{hyprland_commit}"
export GIT_COMMIT_DATE="$(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y-%m-%d)"
export GIT_DIRTY=""
export GIT_COMMITS="0"
cmake -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_CXX_FLAGS="$CXXFLAGS -I$VENDOR_PREFIX/include" \
  -DBUILD_TESTING=OFF \
  -DCMAKE_INSTALL_RPATH="$VENDOR_RPATH" \
  -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON \
  $GL_FLAGS
cmake --build build --parallel %{_smp_build_ncpus}

# 7) hyprlock (screen lock utility, needs OpenGL/EGL)
pushd hyprlock-%{hyprlock_version}
cmake -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_INSTALL_RPATH="$VENDOR_RPATH" \
  -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON \
  $GL_FLAGS
cmake --build build --parallel %{_smp_build_ncpus}
popd

# 8) hypridle, hyprland-guiutils, hyprpaper, hyprlauncher, hyprshutdown (no CMake OpenGL lookup)
for app in hypridle-%{hypridle_version} hyprland-guiutils-%{guiutils_version} hyprpaper-%{hyprpaper_version} \
           hyprlauncher-%{hyprlauncher_version} hyprshutdown-%{hyprshutdown_version}; do
  pushd $app
  # rpath-link: resolves libhyprtoolkit's own deps (hyprlang) for apps that don't link them directly;
  # $LDFLAGS repeated because -DCMAKE_EXE_LINKER_FLAGS replaces the env default
  cmake -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_EXE_LINKER_FLAGS="$LDFLAGS -Wl,-rpath-link,$VENDOR_PREFIX/lib64" \
    -DCMAKE_INSTALL_RPATH="$VENDOR_RPATH" \
    -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON
  cmake --build build --parallel %{_smp_build_ncpus}
  popd
done

%check
# Tests disabled: hyprtester doesn't support vendored deps

%install
VENDOR_PREFIX="$(pwd)/vendor"

# Install Hyprland binaries/data (includes start-hyprland via add_subdirectory)
DESTDIR=%{buildroot} cmake --install build

# Upstream installs the session target to ${CMAKE_INSTALL_LIBDIR} (lib64), where systemd doesn't look
install -d %{buildroot}%{_userunitdir}
mv %{buildroot}%{_libdir}/systemd/user/hyprland-session.target %{buildroot}%{_userunitdir}/
rmdir %{buildroot}%{_libdir}/systemd/user %{buildroot}%{_libdir}/systemd

# Relative alias (upstream installs an absolute symlink)
ln -sf Hyprland %{buildroot}%{_bindir}/hyprland

# Install vendored runtime libs into private prefix
VENDOR_DST=%{buildroot}%{_libexecdir}/%{name}/vendor
install -d "$VENDOR_DST/lib64"
cp -a "$VENDOR_PREFIX"/lib64/lib*.so* "$VENDOR_DST/lib64/"

# Plugin SDK for hyprpm (hyprland-devel): vendored headers, pkg-config and CMake files
cp -a "$VENDOR_PREFIX"/include "$VENDOR_DST/"
cp -a "$VENDOR_PREFIX"/lib64/{pkgconfig,cmake} "$VENDOR_DST/lib64/"
install -d "$VENDOR_DST/share"
cp -a "$VENDOR_PREFIX"/share/{pkgconfig,hyprland-protocols} "$VENDOR_DST/share/"

# hyprwayland-scanner goes system-wide (see its subpackage)
install -Dpm755 "$VENDOR_PREFIX"/bin/hyprwayland-scanner %{buildroot}%{_bindir}/hyprwayland-scanner
install -d %{buildroot}%{_libdir}/cmake %{buildroot}%{_libdir}/pkgconfig
mv "$VENDOR_DST"/lib64/cmake/hyprwayland-scanner %{buildroot}%{_libdir}/cmake/
mv "$VENDOR_DST"/lib64/pkgconfig/hyprwayland-scanner.pc %{buildroot}%{_libdir}/pkgconfig/
sed -i "s|$VENDOR_PREFIX|%{_prefix}|g" %{buildroot}%{_libdir}/pkgconfig/hyprwayland-scanner.pc

# The .pc and CMake files point at the build prefix: relocate them to the installed one
SDK_TEXT="$VENDOR_DST/lib64/pkgconfig $VENDOR_DST/lib64/cmake $VENDOR_DST/share/pkgconfig %{buildroot}%{_libdir}/cmake/hyprwayland-scanner"
grep -rlZ "$VENDOR_PREFIX" $SDK_TEXT | xargs -0 -r sed -i "s|$VENDOR_PREFIX|%{_libexecdir}/%{name}/vendor|g"
if grep -rn "$(pwd)" $SDK_TEXT %{buildroot}%{_libdir}/pkgconfig/hyprwayland-scanner.pc; then
  echo "build paths left in SDK files"; exit 1
fi

# hyprpm runs through a wrapper so its CMake and pkg-config calls find the vendored libraries
# ahead of Fedora's older hypr* -devel packages
mv %{buildroot}%{_bindir}/hyprpm %{buildroot}%{_libexecdir}/%{name}/hyprpm
cat > %{buildroot}%{_bindir}/hyprpm << 'EOF'
#!/bin/sh
vendor=%{_libexecdir}/%{name}/vendor
export PKG_CONFIG_PATH="$vendor/lib64/pkgconfig:$vendor/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
export CMAKE_PREFIX_PATH="$vendor${CMAKE_PREFIX_PATH:+:$CMAKE_PREFIX_PATH}"
exec %{_libexecdir}/%{name}/hyprpm "$@"
EOF
chmod 755 %{buildroot}%{_bindir}/hyprpm

# Install subpackages
for app in hyprlock-%{hyprlock_version} hypridle-%{hypridle_version} \
           hyprland-guiutils-%{guiutils_version} hyprpaper-%{hyprpaper_version} \
           hyprlauncher-%{hyprlauncher_version} hyprshutdown-%{hyprshutdown_version}; do
  DESTDIR=%{buildroot} cmake --install $app/build
done

# Without RUNPATH the binaries and vendored libs can't find the vendored libs they depend on
for elf in %{buildroot}%{_bindir}/{Hyprland,hyprctl,start-hyprland,hyprlock,hypridle,hyprpaper,hyprlauncher,hyprshutdown,hyprland-*} \
           %{buildroot}%{_libexecdir}/%{name}/hyprpm "$VENDOR_DST"/lib64/lib*.so.*.*; do
  readelf -d "$elf" | grep -q 'NEEDED.*lib\(aquamarine\|hypr\)' || continue
  readelf -d "$elf" | grep -q 'RUNPATH.*/vendor/lib64' || { echo "$elf: no vendor RUNPATH"; exit 1; }
done

# hyprpm installs Hyprland's own headers for the running commit and overwrites hyprland.pc
rm -rf %{buildroot}%{_includedir}/hyprland %{buildroot}%{_datadir}/pkgconfig/hyprland.pc

%files
%license LICENSE licenses/*
%doc README.md
# Binaries
%{_bindir}/Hyprland
%{_bindir}/hyprland
%{_bindir}/hyprctl
# start-hyprland watchdog binary
%{_bindir}/start-hyprland
# Vendored libraries
%dir %{_libexecdir}/%{name}
%dir %{_libexecdir}/%{name}/vendor
%dir %{_libexecdir}/%{name}/vendor/lib64
%{_libexecdir}/%{name}/vendor/lib64/lib*.so.*
# Desktop entries
%{_datadir}/wayland-sessions/hyprland.desktop
%{_datadir}/wayland-sessions/hyprland-uwsm.desktop
# Systemd user session target
%{_userunitdir}/hyprland-session.target
# Data files (exclude subpackage configs to avoid ownership conflicts)
%{_datadir}/hypr/
%exclude %{_datadir}/hypr/hyprlock.conf
%exclude %{_datadir}/hypr/hypridle.conf
%{_datadir}/xdg-desktop-portal/hyprland-portals.conf
# Man pages
%{_mandir}/man1/Hyprland.1*
%{_mandir}/man1/hyprctl.1*

%files -n hyprlock
%license hyprlock-%{hyprlock_version}/LICENSE
%{_bindir}/hyprlock
%config(noreplace) %{_sysconfdir}/pam.d/hyprlock
%{_datadir}/hypr/hyprlock.conf

%files -n hypridle
%license hypridle-%{hypridle_version}/LICENSE
%{_bindir}/hypridle
%{_userunitdir}/hypridle.service
%{_datadir}/hypr/hypridle.conf

%files -n hyprland-guiutils
%license hyprland-guiutils-%{guiutils_version}/LICENSE
%{_bindir}/hyprland-dialog
%{_bindir}/hyprland-donate-screen
%{_bindir}/hyprland-run
%{_bindir}/hyprland-update-screen
%{_bindir}/hyprland-welcome

%files -n hyprpaper
%license hyprpaper-%{hyprpaper_version}/LICENSE
%{_bindir}/hyprpaper
%{_userunitdir}/hyprpaper.service

%files -n hyprlauncher
%license hyprlauncher-%{hyprlauncher_version}/LICENSE
%{_bindir}/hyprlauncher

%files -n hyprshutdown
%license hyprshutdown-%{hyprshutdown_version}/LICENSE
%{_bindir}/hyprshutdown

%files devel
%{_bindir}/hyprpm
%{_libexecdir}/%{name}/hyprpm
%{_libexecdir}/%{name}/vendor/include/
%{_libexecdir}/%{name}/vendor/lib64/lib*.so
%{_libexecdir}/%{name}/vendor/lib64/pkgconfig/
%{_libexecdir}/%{name}/vendor/lib64/cmake/
%{_libexecdir}/%{name}/vendor/share/
%{_datadir}/bash-completion/completions/hyprpm
%{_datadir}/fish/vendor_completions.d/hyprpm.fish
%{_datadir}/zsh/site-functions/_hyprpm

%files -n hyprwayland-scanner-devel
%license hyprwayland-scanner-%{hyprwayland_scanner_ver}/LICENSE
%{_bindir}/hyprwayland-scanner
%{_libdir}/cmake/hyprwayland-scanner/
%{_libdir}/pkgconfig/hyprwayland-scanner.pc

%changelog
* Mon Dec 14 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.57.2-4
- Add hyprland-guiutils 0.2.2, hyprpaper 0.8.5, hyprlauncher 0.1.7, hyprshutdown 0.1.2 as subpackages

* Wed Dec 09 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.57.2-2
- Enable hyprpm: add hyprland-devel with the vendored plugin SDK
- Add hyprwayland-scanner-devel, needed by hyprpm outside the vendor prefix
- Stop reporting branch main, so hyprpm can fetch release tags off main
- Ship vendored Lua (need for f44) as libhyprlua with a hl_-prefixed API, usable by plugins

* Mon Nov 16 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.57.2-1
- Update to Hyprland 0.57.2 (patch release, drops rtkit)
- Bump hyprcursor 0.1.13 -> 0.1.14
- Drop GCC 15 patch with Fedora 43 support

* Sat Nov 07 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.57.1-1
- Update to Hyprland 0.57.1 (patch release)
- Bump aquamarine 0.15.1 -> 0.16.0, hyprgraphics 0.5.1 -> 0.6.0, hyprlock 0.9.6 -> 0.9.7

* Sun Nov 01 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.57.0-1
- Update to Hyprland 0.57.0
- Bump hyprutils 0.14.2 -> 0.14.3, hyprland-protocols 0.7.0 -> 0.8.0, Lua 5.5.0 -> 5.5.1
- Add hyprtoolkit 0.6.0

* Thu Sep 17 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.56.2-2
- Bump aquamarine 0.14.0 -> 0.15.1 (ABI break, SOVERSION 13 -> 14)
- Bump hyprutils 0.14.0 -> 0.14.2

* Thu Aug 06 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.56.2-1
- Update to Hyprland 0.56.2
- Bump aquamarine 0.13.0 -> 0.14.0 (ABI break, SOVERSION 12 -> 13)
- Bump hypridle 0.1.7 -> 0.1.8

* Thu Jul 23 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.56.0-1
- Update to Hyprland 0.56.0, Aquamarine 0.12.0 -> 0.13.0
- Bump glaze 7.0.0 -> 7.2.0 to match upstream's tested build
- Bump hyprutils 0.13.1 -> 0.14.0 (fixes virtual-inheritance cast crash on layer surfaces)
- Bump hyprlock 0.9.5 -> 0.9.6 (hyprutils 0.14.0 compat)

* Sun Jun 14 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.4-1
- Update to Hyprland 0.55.4 (patch release)

* Sun Jun 07 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.3-1
- Update to Hyprland 0.55.3 (patch release)
- Bump aquamarine 0.11.0 -> 0.12.0 (ABI changes; rebuilt against vendored lib)

* Mon May 18 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.2-1
- Update to Hyprland 0.55.2 (patch release)

* Thu May 14 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.1-1
- Update to Hyprland 0.55.1 (patch release)

* Sun May 10 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.0-2
- Hide vendored Lua symbols to prevent clash with system liblua-5.4

* Sun May 10 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.55.0-1
- Update to Hyprland 0.55.0
- Bump hyprutils 0.11.0 -> 0.13.1, hyprgraphics 0.5.0 -> 0.5.1
- Bump hyprwire 0.3.0 -> 0.3.1, hyprwayland-scanner 0.4.5 -> 0.4.6, hyprlock 0.9.3 -> 0.9.5
- Vendor Lua 5.5.0 (Hyprland 0.55.0 requires it; Fedora 43/44 ship 5.4)

* Mon Apr 27 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.54.3-3
- Bump aquamarine to 0.11.0

* Mon Apr 06 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.54.3-2
- Add hyprlock 0.9.3 and hypridle 0.1.7 as subpackages
- Vendored libs shared with main Hyprland build

* Sun Mar 29 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.54.3-1
- Update to Hyprland 0.54.3 (patch release)

* Fri Mar 13 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.54.2-1
- Update to Hyprland 0.54.2 (patch release)

* Tue Mar 03 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.54.1-1
- Update to Hyprland 0.54.1 (patch release)

* Sat Jan 31 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.53.3-1
- Update to Hyprland 0.53.3 (patch release)

* Sat Jan 03 2026 Asher Buk <AshBuk@users.noreply.github.com> - 0.53.0-4
- Update to Hyprland 0.53.1 (patch release with bugfixes)
- Refactor: use %%global macros for all dependency versions
- Refactor: create-srpm.sh now parses versions from spec file

* Wed Dec 31 2025 Asher Buk <AshBuk@users.noreply.github.com> - 0.53.0-3
- Update to Hyprland 0.53.0

* Thu Dec 18 2025 Asher Buk <AshBuk@users.noreply.github.com> - 0.52.2-2
- Fix ELF corruption: set RPATH at build time via CMAKE_INSTALL_RPATH
- Remove patchelf post-install which was corrupting ELF program headers
- Binaries are now properly dynamically linked

* Mon Dec 15 2025 Asher Buk <AshBuk@users.noreply.github.com> - 0.52.2-1
- Single-package COPR build for Fedora 43
- Pinned Hyprland deps built from fixed-version sources
- Vendored runtime libs in /usr/libexec to avoid system library conflicts
