from pathlib import Path
import json


class Vocab:
    def __init__(self, path: Path):
        self._path_to_vocab = path
        self.id_to_text: dict[int, str] = self.get_ids_table()

    def get_ids_table(self):
        id_to_text: dict[int, str] = dict()
        with open(self._path_to_vocab, "r", encoding="utf-8") as f:
            loaded: dict[str, int] = json.load(f)
        char_to_byte = self.bpe_decode()
        for key, value in loaded.items():
            try:
                raw_bytes = bytes(char_to_byte[ch] for ch in key)
                id_to_text[value] = raw_bytes.decode("utf-8")
            except (KeyError, UnicodeDecodeError):
                continue
        return id_to_text

    @staticmethod
    def bpe_decode():
        char_to_byte: dict[str, int] = dict()
        for i in range(33, 127):
            char_to_byte[chr(i)] = i
        for i in range(161, 173):
            char_to_byte[chr(i)] = i
        for i in range(174, 256):
            char_to_byte[chr(i)] = i
        n = 0
        for b in range(256):
            if chr(b) not in char_to_byte:
                char_to_byte[chr(256 + n)] = b
                n += 1
        return char_to_byte
