# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Objectionary
# SPDX-License-Identifier: MIT

"""GraphGenerator emits the same ASCII input format in every locale."""

from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
generator = root / 'src/java/generator/GraphGenerator.java'

for language, country in [('en', 'US'), ('ar', 'EG'), ('fa', 'IR')]:
    command = [
        'java', f'-Duser.language={language}', f'-Duser.country={country}',
        str(generator)
    ]
    edges = subprocess.check_output(
        [*command, '0', '3'], text=True, timeout=15,
    ).split()
    assert len(edges) == 9, edges
    assert all(re.fullmatch(r'[0-9]+', token) for token in edges), edges
    triples = list(zip(edges[::3], edges[1::3], edges[2::3]))
    assert [(int(u), int(v)) for u, v, _ in triples] == [(0, 1), (0, 2), (1, 2)]
    assert all(1 <= int(weight) < 100 for _, _, weight in triples), triples
    rows = subprocess.check_output(
        [*command, '1', '3'], text=True, timeout=15,
    ).split()
    assert len(rows) == 3, rows
    assert all(re.fullmatch(r'[0-9]+(?::[0-9]+){4}', row) for row in rows), rows
    for vertex, row in enumerate(rows):
        fields = list(map(int, row.split(':')))
        assert fields[0] == vertex, row
        assert fields[1::2] == [i for i in range(3) if i != vertex], row
        assert all(1 <= weight < 100 for weight in fields[2::2]), row
    print(f'{language}-{country}: edge list and adjacency list passed')
