import tempfile
import unittest
from pathlib import Path

from prepare_notes import prepare_notes, protect_note


class PrepareNotesTests(unittest.TestCase):
    def test_protects_body_and_preserves_front_matter(self):
        content = b"---\r\ntitle: Note\r\n...\r\nMath: {{x}}\r\n"
        self.assertEqual(
            protect_note(content),
            b"---\r\ntitle: Note\r\n...\r\n{% raw %}Math: {{x}}\r\n{% endraw %}",
        )

    def test_note_without_front_matter(self):
        self.assertEqual(
            protect_note(b"Math: {{x}}"),
            b"{% raw %}Math: {{x}}{% endraw %}",
        )

    def test_literal_endraw_is_not_interpreted_as_wrapper_end(self):
        self.assertEqual(
            protect_note(b"before {% endraw %} after"),
            b"{% raw %}before {% endraw %}{{ '{% endraw %}' }}{% raw %} after{% endraw %}",
        )

    def test_only_note_directories_are_modified(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes").mkdir()
            (root / "_includes").mkdir()
            (root / "README.md").write_bytes(b"")
            (root / "notes" / "note.md").write_bytes(b"{{x}}")
            (root / "_includes" / "snippet.md").write_bytes(b"{{x}}")
            self.assertEqual(prepare_notes(root), 1)
            self.assertEqual((root / "notes" / "note.md").read_bytes(), protect_note(b"{{x}}"))
            self.assertEqual((root / "_includes" / "snippet.md").read_bytes(), b"{{x}}")
            self.assertEqual((root / "README.md").read_bytes(), b"")


if __name__ == "__main__":
    unittest.main()
