# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Objectionary
# SPDX-License-Identifier: MIT

"""Check EO Kruskal's printed forest with dense and sparse vertex labels."""

from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
for arguments, expected in [
    ("0 1 5", "MST: (0 1 - 5)"),
    ("1 2 5", "MST: (1 2 - 5)"),
    ("7 42 3 42 1000000000 4 7 1000000000 12", "MST: (7 42 - 3) (42 1000000000 - 4)"),
]:
    result = subprocess.run(
        ["java", "-Xss64M", "-Xmx8G", "-jar", str(root / "target/eo/kruskal/eoc.jar"),
         "kruskal.kruskalApp", *arguments.split()],
        cwd=root / "src/eo", capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, (arguments, result.stderr)
    assert result.stdout.strip() == expected, (arguments, result.stdout, result.stderr)
