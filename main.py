"""Adulthood, Reviewed in One Sentence — Akun 2 (@wantorieta15).

Satu kalimat ulasan bintang satu tentang menjadi dewasa: janji tidur
delapan jam, yang datang malah punggung pegal tanpa sebab dan otak
yang memutar ulang 2014 jam 3 pagi. Ditulis ke entry.txt di
$MAKEFUN_OUTPUT_DIR, atau /output bila variabel itu tidak diset.
"""

import os


class ReviewComposer:
    """Merangkai kalimat ulasan dari potongan frasa yang berurutan."""

    FRAGMENTS = (
        "One star: adulthood promised eight hours of sleep",
        "and delivered a back that aches from nothing",
        "and a brain replaying 2014 at 3 a.m.",
    )

    def __init__(self, fragments=None):
        self.fragments = list(
            fragments if fragments is not None else self.FRAGMENTS
        )

    def compose(self):
        """Gabungkan potongan dengan satu spasi menjadi satu kalimat."""
        return " ".join(part for part in self.fragments if part)


def build_review_text():
    """Kembalikan teks entri final: satu kalimat, tanpa newline akhir."""
    return ReviewComposer().compose()


class EntryWriter:
    """Menulis teks entri ke entry.txt dengan izin baca 0644."""

    FILENAME = "entry.txt"
    FALLBACK_DIR = "/output"

    def __init__(self):
        self.out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or self.FALLBACK_DIR

    def destination(self):
        return os.path.join(self.out_dir, self.FILENAME)

    def write(self, text):
        os.makedirs(self.out_dir, exist_ok=True)
        path = self.destination()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path


def main():
    text = build_review_text()
    EntryWriter().write(text)


if __name__ == "__main__":
    main()
