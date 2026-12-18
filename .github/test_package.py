import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

from check_package import PACKAGE, build, read_tree, validate


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.files = read_tree()

    def test_reproducible_archive_contains_only_the_installable_files(self):
        with TemporaryDirectory() as directory:
            archive, first = build(self.files, Path(directory))
            contents = archive.read_bytes()
            with zipfile.ZipFile(io.BytesIO(contents)) as package:
                self.assertEqual(len(package.namelist()), 15)
                self.assertEqual(set(package.namelist()), PACKAGE)
                for name, original in self.files.items():
                    self.assertEqual(package.read(name), original)
            _, second = build(dict(reversed(self.files.items())), Path(directory))
            self.assertEqual(first, second)

    def test_rejects_unexpected_or_missing_paths(self):
        with self.assertRaises(ValueError):
            validate({**self.files, "notes.md": b"notes"})
        del self.files["skills/support-kb/SKILL.md"]
        with self.assertRaises(ValueError):
            validate(self.files)

    def test_tree_rejects_an_unlisted_repository_path(self):
        with patch("subprocess.check_output", return_value=b"100644 blob 123\tnotes.md\0"):
            with self.assertRaisesRegex(ValueError, "Unapproved repository path"):
                read_tree()

    def test_rejects_executables_symlinks_and_submodules(self):
        for mode in [b"100755 blob", b"120000 blob", b"160000 commit"]:
            with self.subTest(mode=mode), patch("subprocess.check_output", return_value=mode + b" 123\tREADME.md\0"):
                with self.assertRaisesRegex(ValueError, "non-executable"):
                    read_tree()

    def test_rejects_invalid_configuration(self):
        with self.assertRaisesRegex(ValueError, "Duplicate JSON key"):
            validate({**self.files, ".mcp.json": b'{"mcpServers":{},"mcpServers":{}}'})
        for change in [
            b'{"mcpServers":',
            self.files[".mcp.json"].replace(b"/mcp/support", b"/mcp/extra"),
            b'{"mcpServers":{"garrio-support":{"command":"unapproved"}}}',
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate({**self.files, ".mcp.json": change})
        plugin = json.loads(self.files["plugin.json"])
        plugin["extensions"]["ai.garrio"]["scopes"].append("additional")
        with self.assertRaises(ValueError):
            validate({**self.files, "plugin.json": json.dumps(plugin).encode()})

    def test_rejects_sensitive_content_and_unapproved_links(self):
        for text in [b"api_key = " + b"x" * 20, b"https://example.invalid/file"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                validate({**self.files, "README.md": text})

    def test_rejects_invalid_frontmatter(self):
        skill = "skills/support-kb/SKILL.md"
        lines = self.files[skill].decode().splitlines()
        lines[2] = "description: " + json.loads(lines[2].removeprefix("description: "))
        with self.assertRaises(ValueError):
            validate({**self.files, skill: "\n".join(lines).encode()})
