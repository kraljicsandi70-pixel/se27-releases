# SE 27 – Your Personal Director of Football

Independent, read-only companion for **Football Manager 27** (Windows 10/11).

## Download
**[Download the latest SE 27 installer](https://github.com/kraljicsandi70-pixel/se27-releases/releases/latest/download/SE27-Setup.exe)**

- Version and SHA-256 of every release: see the [Releases](https://github.com/kraljicsandi70-pixel/se27-releases/releases) page and `SHA256SUMS.txt`.
- SE 27 is not code-signed yet, so Windows SmartScreen may warn you. Compare the SHA-256 with the value published here before choosing *More info → Run anyway*.
- The app reads your save on your PC and never modifies the save or the game.

## Early Access
Free Early Access: full Premium is unlocked automatically while you are online, until the end of 26 December 2026 (Croatian time). After that SE 27 continues as the free edition – nothing is charged. Premium (€9.99 one-time + VAT where applicable) is planned; the launch date is not guaranteed.

## Source for LGPL components
SE 27 uses Qt 6.12.1 and Qt for Python under the GNU LGPL v3. The corresponding source archives are published next to each installer in `<version>/qt-source-6.12.1/` (see `QT-SOURCE-AND-REPLACEMENT.md` inside the installed app for replacement instructions).

## How updates work
The app reads the signed file `release.json` from this repository. Each installer is verified against its Ed25519 signature, size and SHA-256 before it is offered.

## Support and privacy
- Support: skdigital.support@gmail.com
- Privacy policy: {{PRIVACY_URL}}

*SE 27 is an independent product by SK Digital Solutions. It is not affiliated with, endorsed or sponsored by Sports Interactive or SEGA. Football Manager is a trademark of Sports Interactive Limited.*
