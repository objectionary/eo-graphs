# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Objectionary
# SPDX-License-Identifier: MIT

"""An adjacency list must keep a vertex even when it has no edges."""

from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
generator = root / 'src/java/generator/GraphGenerator.java'
dijkstra = root / 'src/java/dijkstra/Dijkstra.java'


def generate(form, size):
    return subprocess.check_output(
        ['java', str(generator), str(form), str(size)], text=True, timeout=15,
    ).split()


assert generate(1, 0) == []
assert generate(0, 1) == []
for size in (2, 3):
    rows = generate(1, size)
    assert [int(row.split(':')[0]) for row in rows] == list(range(size)), rows
    for vertex, row in enumerate(rows):
        neighbors = row.split(':')[1::2]
        assert list(map(int, neighbors)) == [i for i in range(size) if i != vertex], rows
rows = generate(1, 1)
assert rows == ['0'], rows
assert subprocess.check_output(
    ['java', str(dijkstra), *rows], text=True, timeout=15,
).strip() == 'Paths: 0'
