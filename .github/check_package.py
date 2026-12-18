"""Verify the public Support distribution and produce a reproducible ZIP."""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_STORED, ZipFile, ZipInfo

SKILLS = {"shopify-support-best-practices", "support-queue", "support-kb"}
PACKAGE = {
    "LICENSE", "README.md", "GEMINI.md", "plugin.json", "mcp.json", ".mcp.json",
    ".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json",
    ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".muse-plugin/plugin.json",
    "gemini-extension.json",
} | {f"skills/{name}/SKILL.md" for name in SKILLS}
CONTROLS = {
    ".github/check_package.py", ".github/test_package.py",
    ".github/workflows/skills.yml",
}
SERVER = "https://shopapp.garr.io/mcp/support"
NAME = "garrio-support"
URLS = {
    SERVER, "https://shopapp.garr.io/.well-known/oauth-protected-resource/mcp/support",
    "https://merchant-oauth.garr.io/",
    "https://merchant-oauth.garr.io/.well-known/oauth-authorization-server",
    "https://merchant-oauth.garr.io/support/codex/config.toml",
    "https://github.com/Garrio-Inc/garrio-skills", "https://apps.shopify.com/garrio",
    "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
    "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
} | {"https://garrio.ai" + p for p in (
    "", "/connect", "/privacy-policy", "/security", "/pricing", "/setup.md",
    "/terms-of-service", "/tools/support", "/waitlist",
    "/brand/garrio-icon-light-512.png", "/brand/garrio-icon-dark-512.png",
)} | {f"https://garrio.ai/.well-known/agent-skills/{name}/SKILL.md" for name in SKILLS}
SECRET = re.compile(
    r"-----BEGIN [^\n]*PRIVATE KEY-----|\b(?:gh[pousr]_|github_pat_|shpat_|sk_live_|"
    r"AKIA|ASIA|xox[baprs]-|sk-proj-)[a-z0-9_-]{12,}|"
    r"\b(?:password|client_secret|access_token|refresh_token|api_key)\s*[\"']?\s*[:=]\s*[\"']?[^\s\"']{8,}",
    re.I,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    require(len(dict(pairs)) == len(pairs), "Duplicate JSON key")
    return dict(pairs)


def check_text(path, text):
    require("\0" not in text and not text.startswith("#!"), f"Unexpected file format in {path}")
    require(not SECRET.search(text), f"Possible sensitive value in {path}")
    for url in re.findall(r"""(?i)\b(?:https?|ftp|wss?)://[^\s"'`<>\[\](){}]+""", text):
        require(url.rstrip(".,;") in URLS, f"Unapproved URL in {path}")


def validate(files):
    require(set(files) == PACKAGE, "Package must contain exactly the approved files")
    configs = {}
    for path, data in files.items():
        require(0 < len(data) <= 256 * 1024, f"Unexpected size for {path}")
        text = data.decode("utf-8")
        check_text(path, text)
        if path.endswith(".json"):
            config = json.loads(text, object_pairs_hook=unique_object)
            check_text(path, json.dumps(config, ensure_ascii=False))
            configs[path] = config
        if path.endswith("/SKILL.md"):
            lines = text.splitlines()
            require(len(lines) > 5 and lines[0] == lines[4] == "---"
                    and lines[1] == f"name: {Path(path).parent.name}", f"Invalid skill header in {path}")
            for line, key in zip(lines[2:4], ["description", "argument-hint"]):
                prefix = key + ": "
                require(line.startswith(prefix), f"Missing {key} in {path}")
                value = json.loads(line[len(prefix):])
                require(isinstance(value, str) and value.strip(), f"Invalid {key} in {path}")

    plugin = configs["plugin.json"]
    version = plugin["version"]
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", version), "Invalid version")
    require(plugin["name"] == "garrio-skills" and plugin["license"] == "MIT", "Unexpected identity")
    require(plugin["extensions"]["ai.garrio"]["scopes"] == ["support:agent", "offline_access"],
            "Unexpected OAuth scopes")
    for name in [".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
                 ".muse-plugin/plugin.json", "gemini-extension.json"]:
        require(configs[name]["version"] == version and configs[name]["name"] == NAME,
                f"Version or plugin name mismatch in {name}")
    claude = configs[".claude-plugin/marketplace.json"]
    require(claude["metadata"]["version"] == version and len(claude["plugins"]) == 1
            and claude["plugins"][0]["version"] == version, "Claude version mismatch")

    # Pin all non-copy fields, including every transport, scope, local path,
    # registration and allowed manifest key. Changing a command or adding an
    # extra configuration field must never pass as a description update.
    for path, obj in configs.items():
        for key in ["description", "version"]:
            if key in obj:
                require(isinstance(obj[key], str), f"Invalid {key} in {path}")
                obj[key] = ""
    for obj in [claude["metadata"], claude["plugins"][0]]:
        require(isinstance(obj["description"], str), "Invalid marketplace description")
        obj["description"] = obj["version"] = ""
    listing = plugin["extensions"]["com.openai"]
    for key in ["shortDescription", "longDescription"]:
        require(isinstance(listing[key], str), "Invalid listing")
        listing[key] = ""
    encoded = json.dumps(configs, sort_keys=True, separators=(",", ":")).encode()
    require(hashlib.sha256(encoded).hexdigest() == CONFIG_SHA256, "Unreviewed plugin configuration")
    return version


# Canonical JSON of the nine reviewed manifests with only version and copy cleared.
CONFIG_SHA256 = "e2472c0208e2a6afb6a9cfc82c72e46ec5315001277310a1886f263f43f16a8b"


def read_tree(revision="HEAD"):
    rows = subprocess.check_output(["git", "ls-tree", "-rz", revision]).split(b"\0")
    files = {}
    for row in filter(None, rows):
        info, path = row.split(b"\t", 1)
        mode, kind, oid = info.split()
        require(mode == b"100644" and kind == b"blob", "Only regular non-executable files are allowed")
        path = path.decode()
        require(path in PACKAGE | CONTROLS, "Unapproved repository path")
        if path in PACKAGE:
            files[path] = subprocess.check_output(["git", "cat-file", "blob", oid])
    return files


def build(files, directory):
    version = validate(files)
    path = directory / f"garrio-skills-{version}.zip"
    with ZipFile(path, "w", compression=ZIP_STORED) as output:
        for name in sorted(files):
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            output.writestr(entry, files[name])
    return path, hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=True)
    archive, digest = build(read_tree(), root)
    print(f"{digest}  {archive.name}")
