"""Verify the signed release format shared by the Windows client and publisher."""
from base64 import b64decode
from hashlib import file_digest
import json
from pathlib import Path
import re

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

PRODUCT = "SE 27"
SETUP_NAME = "FM27-Scouting-ELITE-Setup.exe"
HEX_SHA256 = re.compile(r"[0-9a-f]{64}")
COMMIT_SHA = re.compile(r"[0-9a-f]{40}")
FIELDS = {"schema", "product", "version", "installer", "size_bytes", "sha256", "commit"}


def version_tuple(value: str) -> tuple[int, ...]:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,5}){3}", value):
        raise ValueError("Expected a four-part numeric version")
    parts = tuple(map(int, value.split(".")))
    if max(parts) > 65535:
        raise ValueError("Windows version component out of range")
    return parts


def validate_manifest(manifest: dict) -> None:
    if not isinstance(manifest, dict) or set(manifest) != FIELDS:
        raise ValueError("Unsupported manifest fields")
    if manifest["schema"] != 1 or manifest["product"] != PRODUCT or manifest["installer"] != SETUP_NAME:
        raise ValueError("Unexpected product or installer")
    version_tuple(manifest["version"])
    if type(manifest["size_bytes"]) is not int or manifest["size_bytes"] <= 0:
        raise ValueError("Invalid installer length")
    if not isinstance(manifest["sha256"], str) or not HEX_SHA256.fullmatch(manifest["sha256"]):
        raise ValueError("Invalid SHA-256")
    if not isinstance(manifest["commit"], str) or not COMMIT_SHA.fullmatch(manifest["commit"]):
        raise ValueError("Invalid Git commit")


def installer_matches(manifest: dict, installer: Path) -> bool:
    if installer.name != manifest["installer"] or installer.stat().st_size != manifest["size_bytes"]:
        return False
    with installer.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest() == manifest["sha256"]


class NoUpdate(ValueError):
    """The trusted release is equal to or older than the installed version."""


def verify_manifest(envelope: bytes, trusted_key: Ed25519PublicKey, current_version: str) -> dict:
    if len(envelope) > 4096:
        raise ValueError("Oversized release manifest")
    payload = json.loads(envelope)
    if not isinstance(payload, dict) or set(payload) != {"manifest", "signature"}:
        raise ValueError("Invalid signed release envelope")
    body = b64decode(payload["manifest"], validate=True)
    signature = b64decode(payload["signature"], validate=True)
    try:
        trusted_key.verify(signature, body)
    except InvalidSignature as exc:
        raise ValueError("Release signature is invalid") from exc
    manifest = json.loads(body)
    validate_manifest(manifest)
    if version_tuple(manifest["version"]) <= version_tuple(current_version):
        raise NoUpdate("Release is not newer than the installed version")
    return manifest


def verify_release(envelope: bytes, trusted_key: Ed25519PublicKey, installer: Path, current_version: str) -> dict:
    manifest = verify_manifest(envelope, trusted_key, current_version)
    if not installer_matches(manifest, installer):
        raise ValueError("Installer SHA-256 or length does not match the signed release")
    return manifest
