"""
ClipDock launcher v1.3.0.

The app's code lives next to this file, bundled and encrypted, in clipdock.dat. This file decrypts
it in memory and runs it - nothing is ever written back to disk as plain .py. This keeps the actual
source out of a casual "open it in Notepad", though anyone willing to read this loader can reverse it
(Python has to see the plain code to run it, so this is not meant to stop a determined reverse engineer).
The real, editable source lives in this project's app_source/ folder, not in this file.
"""
VERSION = "1.3.0"  # read by install_shortcut.bat; the real app's own VERSION is inside clipdock.dat
import ctypes
import hashlib
import json
import os
import sys
import types

if sys.platform != "win32":
    sys.exit("ClipDock runs on Windows only.")

_HERE = os.path.dirname(os.path.abspath(__file__))
_MASKED = bytes.fromhex("168ecdfc8fe90a92a79eb5eb8b3fa826b968f73ab9370087")
_MASK = bytes.fromhex("4ad627a2c1cfd381a8e3f42fefa5ff43582c0efccb1489b1")
_KEY = bytes(a ^ b for a, b in zip(_MASKED, _MASK))


def _keystream(key, n):
    out = bytearray()
    counter = 0
    while len(out) < n:
        out += hashlib.sha256(key + counter.to_bytes(4, "big")).digest()
        counter += 1
    return bytes(out[:n])


def xor_crypt(data, key):
    """Symmetric: the same call encrypts and decrypts (XOR with a SHA-256 keystream)."""
    ks = _keystream(key, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

try:
    with open(os.path.join(_HERE, "clipdock.dat"), "rb") as _f:
        _blob = _f.read()
    _sources = json.loads(xor_crypt(_blob, _KEY).decode("utf-8"))
except Exception as _e:
    try:
        ctypes.windll.user32.MessageBoxW(
            None, "ClipDock couldn't start: " + str(_e) + "\n\nTry running install_shortcut.bat again.",
            "ClipDock", 0x10)
    except Exception:
        pass
    sys.exit(1)

for _name in ("cd_core", "cd_win"):
    _mod = types.ModuleType(_name)
    _mod.__file__ = os.path.join(_HERE, _name + ".py")
    sys.modules[_name] = _mod
    exec(compile(_sources[_name + ".py"], _mod.__file__, "exec"), _mod.__dict__)

_main_globals = {"__name__": "__main__", "__file__": os.path.join(_HERE, "clipdock.pyw")}
exec(compile(_sources["clipdock_main.py"], _main_globals["__file__"], "exec"), _main_globals)
