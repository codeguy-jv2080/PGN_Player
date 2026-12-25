import pytest

from pgn_player.speech import WindowsVoice, spoken_move


@pytest.mark.parametrize("san, words", [
    ("e4", "E four"), ("Nf3", "Knight F three"), ("e5", "E five"),
    ("Bxc6", "Bishop takes C six"), ("O-O", "Kingside castle"),
    ("O-O-O+", "Queenside castle, check"), ("Qh5+", "Queen H five, check"),
    ("Qxf7#", "Queen takes F seven, checkmate"), ("exd6", "E takes D six"),
    ("axb8=N+", "A takes B eight promotes to Knight, check"),
    ("R1e2", "Rook from one to E two"), ("Nbd2", "Knight from B to D two"),
    ("Qh4xe1", "Queen from H four takes E one"),
    ("--", ""), ("<voice>ignored</voice>", ""),
])
def test_english_move_announcements(san, words):
    assert spoken_move(san) == words


@pytest.mark.parametrize("san, xml", [
    *((f"{file}2", f"<spell>{file.upper()}</spell> two") for file in "abcdefgh"),
    ("e4", "<spell>E</spell> four"),
    ("Ra8+", 'Rook <spell>A</spell> <rate speed="-2"><pron sym="ey 1 t">eight</pron></rate>, check'),
    ("R8a7", 'Rook from <rate speed="-2"><pron sym="ey 1 t">eight</pron></rate> to <spell>A</spell> seven'),
    ("Nf3", "Knight <spell>F</spell> three"),
    ("exd5", "<spell>E</spell> takes <spell>D</spell> five"),
    ("O-O", "Kingside castle"),
])
def test_sapi_spells_only_file_letters(san, xml):
    voice = WindowsVoice.__new__(WindowsVoice)
    voice._voice = object()
    calls = []
    voice._speak = lambda *args: calls.append(args) or 0
    voice.speak(spoken_move(san))
    assert calls == [(voice._voice, xml, 1 | 2 | 8 | 128, None)]
