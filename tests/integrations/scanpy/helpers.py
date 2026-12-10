"""Chart traversal and independent expectations shared by integration tests."""

import re
from typing import Any


def patch_scanpy_setting(monkeypatch, settings, name: str, value: bool) -> None:
    """Restore display settings on both the legacy class and 1.13's instance."""
    # pytest cannot restore a property defined on the legacy metaclass.
    attribute = f"_{name}" if isinstance(settings, type) else name
    monkeypatch.setattr(settings, attribute, value)


def units(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Return leaf views while retaining layers as one plotting panel."""
    if "surround" in spec:
        return units(spec["spec"])
    for composition in ("concat", "hconcat", "vconcat"):
        if composition in spec:
            return [unit for child in spec[composition] for unit in units(child)]
    return [spec]


def leaf_marks(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """Return leaf marks in draw order, including nested value layers."""
    if "surround" in spec:
        sides = [
            track
            for side in spec["surround"].values()
            for track in (side["views"] if isinstance(side, dict) else side)
        ]
        return [mark for child in [spec["spec"], *sides] for mark in leaf_marks(child)]
    if "layer" in spec:
        return [
            {
                **mark,
                "encoding": {**spec.get("encoding", {}), **mark.get("encoding", {})},
            }
            for child in spec["layer"]
            for mark in leaf_marks(child)
        ]
    return [spec]


def embedding_legend(panel: dict[str, Any]) -> dict[str, Any] | None:
    """Read an embedding's native legend defaults and any explicit color override."""
    color = points(panel)["encoding"]["color"]
    if "legend" in color and color["legend"] is None:
        return None
    return {**panel.get("config", {}).get("legend", {}), **color.get("legend", {})}


def name_embedding_scales(spec: dict[str, Any], prefix: str) -> dict[str, Any]:
    """Name only inspected test scales; production charts keep native scale identity."""
    for axis in ("x", "y"):
        channel = spec.get("encoding", {}).get(axis, {})
        if channel.get("scale", {}).get("zoom") and channel.get("field", "").startswith(
            "_coord_"
        ):
            channel["scale"]["name"] = (
                f"{prefix}-{axis}-{channel['field'].rsplit('_', 1)[1]}"
            )
    for key in ("layer", "hconcat", "vconcat", "concat"):
        for child in spec.get(key, []):
            name_embedding_scales(child, prefix)
    return spec


def points(panel: dict[str, Any]) -> dict[str, Any]:
    """Find the point mark that owns the native color scale and guide."""
    return next(
        layer
        for layer in leaf_marks(panel)
        if "scale" in layer.get("encoding", {}).get("color", {})
    )


def index_position(slot, count, padding, extent, cuts=()):
    """Project an expected slot through fixed four-pixel gaps, independently of Core."""
    step = (extent - 4 * len(cuts)) / (count + 2 * padding)
    return (slot + padding) * step + 4 * sum(cut <= slot for cut in cuts)


def tree_paths(root):
    """Read complete native tree paths, checking that each elbow has two straight legs."""
    paths = []
    for group in root.iter():
        if group.get("stroke") != "#555555":
            continue
        for element in group:
            path = element.get("d", "")
            assert re.fullmatch(r"M[-+\d., eE]+L[-+\d., eE]+L[-+\d., eE]+", path), path
            values = list(
                map(float, re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", path))
            )
            assert len(values) == 6, element.attrib
            points = [values[i : i + 2] for i in range(0, 6, 2)]
            assert all(a[0] == b[0] or a[1] == b[1] for a, b in zip(points, points[1:]))
            paths.append(points)
    return paths


def tree_segments(root):
    """Return the nonzero legs of native tree paths for alignment checks."""
    return [
        [*start, *stop]
        for path in tree_paths(root)
        for start, stop in zip(path, path[1:])
        if start != stop
    ]


def scanpy_rank_labels(family, adata, *args, **options):
    """Read upstream rank labels locally because NumPy tie order varies by platform."""
    import matplotlib.pyplot as plt
    import scanpy as sc

    getattr(sc.pl, family)(adata, *args, show=False, **options)
    figure = plt.gcf()
    try:
        return [
            [
                (text.get_position()[0], text.get_text(), text.get_position()[1])
                for text in axis.texts
            ]
            for axis in figure.axes
        ]
    finally:
        plt.close(figure)


def records(chart):
    """Return the shared table of a single-source chart."""
    spec = chart.to_dict()
    return spec["datasets"][spec["data"]["name"]]


def grid_labels(spec: dict[str, Any], axis: str) -> list[str]:
    """Read native category labels or positional side labels from a matrix chart."""
    scale = spec["scales"][axis]
    if scale.get("type") == "band":
        return list(scale["domain"])
    side = "bottom" if axis == "x" else "left"
    labels = spec["surround"][side][0]
    return [row["label"] for row in spec["datasets"][labels["data"]["name"]]]
