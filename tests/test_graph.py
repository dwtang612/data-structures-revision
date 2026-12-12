import pytest

from structures.graph import Graph


def sample():
    #   A - B
    #   |   |
    #   C - D - E
    g = Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "D")
    g.add_edge("D", "E")
    return g


def test_vertices_and_neighbors():
    g = sample()
    assert g.vertices() == ["A", "B", "C", "D", "E"]
    assert g.neighbors("A") == ["B", "C"]
    assert g.neighbors("D") == ["B", "C", "E"]
    with pytest.raises(KeyError):
        g.neighbors("Z")


def test_undirected_edges_go_both_ways():
    g = sample()
    assert g.has_edge("A", "B")
    assert g.has_edge("B", "A")
    assert not g.has_edge("A", "E")


def test_directed_edges_go_one_way():
    g = Graph(directed=True)
    g.add_edge(1, 2)
    assert g.has_edge(1, 2)
    assert not g.has_edge(2, 1)
    assert g.neighbors(2) == []


def test_add_vertex_twice():
    g = Graph()
    g.add_vertex("A")
    g.add_vertex("A")
    assert g.vertices() == ["A"]


def test_bfs_order():
    assert sample().bfs("A") == ["A", "B", "C", "D", "E"]


def test_dfs_order():
    assert sample().dfs("A") == ["A", "B", "D", "C", "E"]


def test_traversal_only_reaches_connected_vertices():
    g = sample()
    g.add_vertex("F")
    assert "F" not in g.bfs("A")
    assert g.dfs("F") == ["F"]


def test_bfs_unknown_start():
    with pytest.raises(KeyError):
        sample().bfs("Z")


def test_shortest_path():
    g = sample()
    assert g.shortest_path("A", "E") == ["A", "B", "D", "E"]
    assert g.shortest_path("A", "A") == ["A"]
    g.add_vertex("F")
    assert g.shortest_path("A", "F") is None
