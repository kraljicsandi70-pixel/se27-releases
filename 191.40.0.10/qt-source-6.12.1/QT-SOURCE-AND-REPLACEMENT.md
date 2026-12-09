# Qt libraries shipped with SE 27

SE 27 uses Qt 6.12.1, PySide6 Essentials 6.12.1 and Shiboken6 6.12.1. The Qt
libraries and bindings used by SE 27 are distributed under the GNU LGPL
version 3, with their applicable third-party notices. The complete LGPLv3
and GPLv3 texts are installed in `THIRD-PARTY-LICENSES/Qt-6.12.1`.

The LGPL permits you to copy, modify and redistribute the covered libraries
under its terms. You may reverse engineer the combined work to debug your
modifications to those libraries. Any SE 27 licence terms are subject to
these rights.

## Source archives

SK Digital Solutions provides the `qt-source-6.12.1` source bundle alongside
the corresponding SE 27 installer through the same download channel, at no
charge. Compare the archives with the bundle's `SHA256SUMS.txt`. The archives
include their original notices and upstream build files.

| Archive prefix | Installed components |
|---|---|
| qtbase | Qt6Core, Qt6Gui, Qt6Network and Qt6Widgets, Windows platform and style, TLS backends and base image plugins |
| qtsvg | Qt6Svg, SVG image plugin and SVG icon engine |
| qtimageformats | Additional image plugins, including ICNS, TGA, TIFF, WBMP and WebP |
| pyside-setup | PySide6 extension modules, the PySide6 runtime and Shiboken6 runtime and extension |

SE 27 uses the Qt for Python wheels published on PyPI. SK Digital Solutions
does not patch the Qt library or binding sources. Building the application
with Nuitka selects and copies the shared libraries and their dependencies.

## Building and using replacements on Windows

1. Use Windows x64, Visual Studio 2022 (MSVC x64), CMake and Ninja. Configure
   the Qt sources for a shared release build, keeping the features needed
   by the libraries and plugins above. Build Qt Base first, then build SVG and
   Image Formats with the same Qt toolchain and install prefix. See
   https://doc.qt.io/qt-6/windows-building.html.
2. Build the matching PySide6 Essentials and Shiboken6 libraries and
   extensions with that Qt build. Use the same architecture and Python ABI
   as the installer (CPython 3.14 x64). The source includes the build scripts.
   See https://doc.qt.io/qtforpython-6/building_from_source/index.html.
3. Close SE 27. Make a backup of the installation directory. In that
   directory, replace the matching Qt and binding DLLs in place. Replace
   the associated `.pyd` files in `PySide6` and `shiboken6` and required
   plugins under `PySide6/qt-plugins` with their compatible counterparts.
   Preserve the filenames and directory layout. Keep plugins and libraries
   from the same compatible build. You can also launch from a writable copy
   of the installation directory.
4. Start SE 27 from that directory. Its shared library loader uses the
   files on disk. A future installer can restore the bundled versions.

The update signature protects the downloaded installer. It is not a
restriction on replacing already-installed LGPL libraries.
