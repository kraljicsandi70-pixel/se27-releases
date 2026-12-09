"""Download verified SE 27 updates. Opening an installer is a separate user action."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from release_manifest import installer_matches, verify_manifest, version_tuple

MAX_INSTALLER_BYTES = 100 * 1024 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None


@dataclass(frozen=True)
class UpdateSource:
    manifest_url: str
    public_key: Ed25519PublicKey
    current_version: str

    def __post_init__(self):
        url = urlsplit(self.manifest_url)
        if (url.scheme != "https" or not url.hostname or url.username or url.password or url.query or url.fragment
                or not url.path.endswith("/release.json")):
            raise ValueError("Invalid SE 27 update URL")
        version_tuple(self.current_version)


def release_source(url: str, public_key_hex: str, version: str) -> UpdateSource | None:
    if not url and not public_key_hex:
        return None
    if not url or not public_key_hex or len(public_key_hex) != 64:
        raise ValueError("A valid manifest URL and public signing key are both required")
    return UpdateSource(url, Ed25519PublicKey.from_public_bytes(bytes.fromhex(public_key_hex)), version)


def configured_source() -> UpdateSource | None:
    try:
        from release_config import UPDATE_MANIFEST_URL, UPDATE_PUBLIC_KEY_HEX, WINDOWS_FILE_VERSION
    except ImportError:
        return None
    return release_source(UPDATE_MANIFEST_URL, UPDATE_PUBLIC_KEY_HEX, WINDOWS_FILE_VERSION)


def _open(url, opener):
    transport = opener or build_opener(NoRedirect()).open
    return transport(Request(url, headers={"Accept-Encoding": "identity"}), timeout=12)


def check_update(source: UpdateSource, *, opener=None) -> bytes:
    with _open(source.manifest_url, opener) as response:
        envelope = response.read(4097)
    verify_manifest(envelope, source.public_key, source.current_version)
    return envelope


def download_update(source: UpdateSource, envelope: bytes, destination: Path, *, opener=None) -> Path:
    manifest = verify_manifest(envelope, source.public_key, source.current_version)
    size = manifest["size_bytes"]
    if size > MAX_INSTALLER_BYTES:
        raise ValueError("SE 27 update exceeds the allowed installer size")

    folder = destination / manifest["version"]
    folder.mkdir(parents=True, exist_ok=True)
    installer = folder / manifest["installer"]
    if installer.is_file() and installer_matches(manifest, installer):
        return installer

    url = urljoin(source.manifest_url, f'{manifest["version"]}/{manifest["installer"]}')
    temporary = None
    try:
        count = 0
        checksum = sha256()
        with _open(url, opener) as response, NamedTemporaryFile(dir=folder, delete=False) as out:
            temporary = Path(out.name)
            while chunk := response.read(1024 * 1024):
                count += len(chunk)
                if count > size:
                    raise ValueError("Installer exceeds its signed size")
                checksum.update(chunk)
                out.write(chunk)
        if count != size or checksum.hexdigest() != manifest["sha256"]:
            raise ValueError("Installer does not match its signed size and SHA-256")
        temporary.replace(installer)
        temporary = None
        return installer
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
