"""Candidate tests against pysal/libpysal PR 979 at 1139711425e18b54fffa8dd64857f2ba4cac4489.

Run in a checkout of that revision with pytest and the graph dependencies:
python -m pytest -q test_korean_encoding.py
"""

import pytest

graph = pytest.importorskip("libpysal.graph")


@pytest.mark.parametrize("fmt", ["gal", "gwt"])
def test_cp949_korean_ids(tmp_path, fmt):
    # Include a Hangul syllable outside the KS X 1001 subset of CP949.
    a, b = "청주", "대전힣"
    assert len("힣".encode("cp949")) == 2

    if fmt == "gal":
        payload = f"2\n{a} 1\n{b}\n{b} 1\n{a}\n"
        expected = graph.Graph.from_dicts({a: [b], b: [a]})
    else:
        payload = f"0 2 Unknown Unknown\n{a} {b} 1\n{b} {a} 2\n"
        expected = graph.Graph.from_arrays([a, b], [b, a], [1, 2])

    path = tmp_path / f"legacy.{fmt}"
    path.write_bytes(payload.encode("cp949"))
    read = getattr(graph, f"read_{fmt}")
    result = read(str(path), encoding="cp949")
    assert result == expected

    dest = tmp_path / f"export.{fmt}"
    getattr(result, f"to_{fmt}")(str(dest), encoding="cp949")
    assert dest.read_bytes().decode("cp949").splitlines() == payload.splitlines()
    assert read(str(dest), encoding="cp949") == expected
