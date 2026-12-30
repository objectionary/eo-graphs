# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Objectionary
# SPDX-License-Identifier: MIT

"""Check that C++ Kruskal does not report a disconnected forest as an MST."""

from pathlib import Path
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temporary:
    exe = Path(temporary) / 'kruskal'
    subprocess.run(['g++', str(root / 'src/cpp/kruskal.cpp'), '-o', str(exe)], check=True)
    for edges in [
        [(0, 1, 1), (2, 3, 1)],
        [(0, 1, 2), (1, 2, 3), (3, 4, 4)],
    ]:
        for order in [edges, list(reversed(edges))]:
            args = [str(value) for edge in order for value in edge]
            result = subprocess.run(
                [str(exe), *args], capture_output=True, text=True, timeout=5,
            )
            assert result.returncode != 0, result
            assert 'disconnected' in result.stderr, result
            assert 'MST:' not in result.stdout, result

    for edges in [
        [(0, 1, 1), (1, 2, 2), (2, 3, 3)],
        [(2, 3, 3), (1, 2, 2), (0, 1, 1)],
    ]:
        args = [str(value) for edge in edges for value in edge]
        result = subprocess.run(
            [str(exe), *args], check=True, capture_output=True, text=True, timeout=5,
        )
        found = re.findall(r'\((\d+) (\d+) - (\d+)\)', result.stdout)
        assert len(found) == 3 and sum(int(weight) for _, _, weight in found) == 6, result
        assert not result.stderr, result

    singleton = subprocess.run(
        [str(exe), '0', '0', '1'], check=True, capture_output=True, text=True, timeout=5,
    )
    assert singleton.stdout.strip() == 'MST:' and not singleton.stderr, singleton
