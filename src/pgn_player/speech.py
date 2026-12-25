"""English chess notation and asynchronous Windows SAPI speech."""
import ctypes
from html import escape
import re
import sys
from uuid import UUID


_PIECES = dict(K="King", Q="Queen", R="Rook", B="Bishop", N="Knight")
_FILES = tuple("ABCDEFGH")
_RANKS = ("one", "two", "three", "four", "five", "six", "seven", "eight")
_COORDS = dict(zip("abcdefgh12345678", _FILES + _RANKS))
_MOVE = re.compile(r"([KQRBN]?)([a-h]?[1-8]?)(x?)([a-h][1-8])(?:=([QRBN]))?")


def spoken_move(san):
    """Accept only generated standard/Chess960 SAN, never comments or PGN text."""
    suffix = {"#": ", checkmate", "+": ", check"}.get(san[-1:], "")
    move = san[:-1] if suffix else san
    if move in ("O-O", "O-O-O"):
        return ("Kingside castle" if move == "O-O" else "Queenside castle") + suffix
    match = _MOVE.fullmatch(move)
    if not match:
        return ""
    piece, origin, capture, target, promotion = match.groups()
    words = [_PIECES[piece]] if piece else []
    if origin:
        if piece:
            words.append("from")
        words.extend(_COORDS[c] for c in origin)
    if capture:
        words.append("takes")
    elif origin:
        words.append("to")
    words.extend(_COORDS[c] for c in target)
    if promotion:
        words.extend(("promotes to", _PIECES[promotion]))
    return " ".join(words) + suffix


class WindowsVoice:
    """Own an ISpVoice on the Qt thread. SAPI does the speaking asynchronously."""

    def __init__(self):
        if sys.platform != "win32":
            raise OSError("Windows speech is unavailable")
        ole = ctypes.WinDLL("ole32")
        self._ole = ole
        self._voice = ctypes.c_void_p()
        # Qt normally owns a single-threaded COM apartment. Balance both
        # S_OK and S_FALSE, but never uninitialize an existing MTA.
        status = ole.CoInitializeEx(None, 2)
        self._initialized = status >= 0
        if status < 0 and status != -2147417850:  # RPC_E_CHANGED_MODE
            raise OSError("Could not initialize COM")
        try:
            clsid = UUID("96749377-3391-11D2-9EE3-00C04F797396").bytes_le
            iid = UUID("6C44DF74-72B9-4992-A1EC-EF996E0422D4").bytes_le
            if ole.CoCreateInstance(clsid, None, 1, iid, ctypes.byref(self._voice)) < 0:
                raise OSError("No Windows speech engine")
            table = ctypes.cast(self._voice, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents

            def method(slot, *args):
                return ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *args)(table[slot])

            # ISpVoiceVtbl from the Windows SDK sapi.h, including inherited methods.
            self._release = method(2)
            self._speak = method(20, ctypes.c_wchar_p, ctypes.c_ulong, ctypes.c_void_p)
            self._wait = method(32, ctypes.c_ulong)
            self._select_david(method(18, ctypes.c_void_p))
        except Exception:
            self.close()
            raise

    def _select_david(self, set_voice):
        """Bind David Desktop to this voice only, without changing SAPI defaults."""
        token = ctypes.c_void_p()
        clsid = UUID("EF411752-3736-4CB4-9C8C-8EF4CCB58EFE").bytes_le
        iid = UUID("14056589-E16C-11D2-BB90-00C04F8EE6C0").bytes_le
        if self._ole.CoCreateInstance(clsid, None, 1, iid, ctypes.byref(token)) < 0:
            raise OSError("Windows voice selection unavailable")
        table = ctypes.cast(token, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        release = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(table[2])
        try:
            # ISpObjectToken::SetId, with fCreateIfNotExist disabled.
            set_id = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_wchar_p,
                                        ctypes.c_wchar_p, ctypes.c_int)(table[15])
            path = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0"
            if set_id(token, None, path, 0) < 0 or set_voice(self._voice, token) < 0:
                raise OSError("Microsoft David Desktop unavailable")
        finally:
            release(token)

    def speak(self, text):
        # Spell only standalone files so A isn't read as an article.
        xml = re.sub(r"\b[A-H]\b", r"<spell>\g<0></spell>", escape(text))
        # Give the final T in rank eight time to sound distinct from file A.
        xml = re.sub(r"\beight\b", '<rate speed="-2"><pron sym="ey 1 t">eight</pron></rate>', xml)
        # SPF_ASYNC | SPF_PURGEBEFORESPEAK | SPF_IS_XML | SPF_PARSE_SAPI
        if self._speak(self._voice, xml, 1 | 2 | 8 | 128, None) < 0:
            raise OSError("Speech failed")

    def busy(self):
        status = self._wait(self._voice, 0)
        if status < 0:
            raise OSError("Speech status unavailable")
        return status == 1  # S_FALSE means still speaking.

    def stop(self):
        if self._voice:
            self._speak(self._voice, None, 1 | 2, None)

    def close(self):
        if self._voice:
            self.stop()
            self._release(self._voice)
            self._voice = ctypes.c_void_p()
        if self._initialized:
            self._ole.CoUninitialize()
            self._initialized = False
