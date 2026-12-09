"""Prepare the notebooks' analysis inputs explicitly, outside the Sphinx build."""

from __future__ import annotations

import argparse
from contextlib import chdir
from http.client import HTTPException
import json
import logging
from pathlib import Path
from shutil import copyfileobj
import sys
from time import perf_counter, sleep
from typing import Any
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "docs/_ext"))

from genomespy_notebook import (  # noqa: E402
    _file_digest,
    _preparation_current,
    _preparation_digest,
    _prepared_paths,
)

log = logging.getLogger(__name__)

_OVARY_ACCESSION = "E-MTAB-8381"
_ATLAS_URL = (
    "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/sc_experiments/"
    f"{_OVARY_ACCESSION}/{_OVARY_ACCESSION}"
)
_ATLAS_CHUNK_SIZE = 8 * 1024**2
_OVARY_FILES = {
    ".aggregated_filtered_counts.mtx.gz": (
        208_797_424,
        "8972e3f6da21762411dde0fec41687458070b7ce106a458c56c41d8cafcba601",
    ),
    ".aggregated_filtered_counts.mtx_cols.gz": (
        162_778,
        "f31c0f143db6c10fba59f9c5be369801faaed9944ce3a867e3c64a5ed6b05d1b",
    ),
    ".aggregated_filtered_counts.mtx_rows.gz": (
        118_447,
        "4cbb259d0a8565f62949a677af0413c54c2841ca09c123859c043f0933eca3db",
    ),
    ".condensed-sdrf.tsv": (
        46_867_776,
        "4213148821e27f31937b760c7047e26b653d4aba35fea5eeae681dee827c247e",
    ),
}


def _download_atlas_file(directory: Path, suffix: str) -> Path:
    size, digest = _OVARY_FILES[suffix]
    path = directory / f"{_OVARY_ACCESSION}{suffix}"
    if path.is_file() and _file_digest(path) == digest:
        return path

    partial = path.with_suffix(path.suffix + ".partial")
    with partial.open("ab") as output:
        # The archive can close long responses early, even after a resumed request.
        for offset in range(output.tell(), size, _ATLAS_CHUNK_SIZE):
            end = min(offset + _ATLAS_CHUNK_SIZE, size) - 1
            request = Request(
                f"{_ATLAS_URL}{suffix}", headers={"Range": f"bytes={offset}-{end}"}
            )
            for attempt in range(6):
                try:
                    with urlopen(request, timeout=30) as response:  # noqa: S310
                        if response.headers.get(
                            "Content-Range"
                        ) != f"bytes {offset}-{end}/{size}" and not (
                            response.status == 200 and offset == 0 and end + 1 == size
                        ):
                            raise OSError(f"Unexpected byte range for {path.name}")
                        copyfileobj(response, output, length=1024**2)
                    if output.tell() != end + 1:
                        raise OSError(f"Incomplete byte range {offset}-{end}")
                    break
                except (OSError, HTTPException) as error:
                    output.truncate(offset)
                    output.seek(offset)
                    if attempt == 5:
                        raise RuntimeError(f"Could not download {path.name}") from error
                    sleep(1 + attempt)

    if _file_digest(partial) != digest:
        partial.unlink()
        raise ValueError(f"Checksum mismatch for {path.name}")
    partial.replace(path)
    return path


def _prepare_ovary_data(dataset_dir: Path) -> None:
    directory = dataset_dir / _OVARY_ACCESSION
    target = directory / f"{_OVARY_ACCESSION}.h5ad"
    if target.is_file():
        return

    import pandas as pd
    from anndata import AnnData
    from anndata.io import read_mtx

    # Scanpy's web endpoint can return 403; seed its cache from the Atlas archive.
    directory.mkdir(parents=True, exist_ok=True)
    matrix, cell_ids, gene_ids, metadata = (
        _download_atlas_file(directory, suffix) for suffix in _OVARY_FILES
    )
    counts = read_mtx(matrix).X.T.tocsr()
    cells = pd.Index(pd.read_csv(cell_ids, sep="\t", header=None)[0], name="cell")
    genes = pd.Index(pd.read_csv(gene_ids, sep="\t", header=None)[1], name="gene")
    if counts.shape != (len(cells), len(genes)) or not (
        cells.is_unique and genes.is_unique
    ):
        raise ValueError(
            f"Matrix dimensions or identifiers do not match {_OVARY_ACCESSION}"
        )

    design = pd.read_csv(
        metadata,
        sep="\t",
        header=None,
        names=["accession", "group", "cell", "kind", "field", "value", "ontology"],
        dtype=str,
        keep_default_na=False,
    )
    if set(design["accession"]) != {_OVARY_ACCESSION} or set(design["cell"]) != set(
        cells
    ):
        raise ValueError(f"Experiment metadata does not match {_OVARY_ACCESSION}")
    obs = pd.DataFrame(index=cells)
    for (kind, field), group in design.groupby(["kind", "field"], sort=False):
        group = group.set_index("cell", verify_integrity=True)
        prefix = {"characteristic": "Sample Characteristic", "factor": "Factor Value"}[
            kind
        ]
        obs[f"{prefix}[{field}]"] = group["value"]
        if group["ontology"].ne("").any():
            obs[f"{prefix} Ontology Term[{field}]"] = group["ontology"]

    partial = target.with_suffix(".partial.h5ad")
    AnnData(counts, obs=obs, var=pd.DataFrame(index=genes)).write_h5ad(
        partial, compression="gzip"
    )
    partial.replace(target)


def main() -> None:
    """Run analysis cells once and cache their AnnData outputs with source hashes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "guides", nargs="*", help="Guide names; default: all prepared guides"
    )
    args = parser.parse_args()
    folder = ROOT / "integrations/scanpy/guides"
    paths = (
        [folder / f"{name}.ipynb" for name in args.guides]
        if args.guides
        else sorted(folder.glob("*.ipynb"))
    )
    if any(path.resolve().parent != folder for path in paths):
        parser.error(
            "Guide names must refer to notebooks in integrations/scanpy/guides."
        )
    import scanpy as sc

    sc.settings.datasetdir = ROOT / "tmp/scanpy-datasets"
    downloads = ROOT / "tmp/scanpy-guide-data/downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    with chdir(downloads):
        for path in paths:
            notebook = json.loads(path.read_text())
            prepared = _prepared_paths(notebook, ROOT)
            if not prepared:
                continue
            if _preparation_current(notebook, ROOT):
                log.info("%s: prepared inputs are current", path.stem)
                continue
            started = perf_counter()
            if path.stem == "umap":
                _prepare_ovary_data(sc.settings.datasetdir)
            namespace: dict[str, Any] = {"__name__": "__genomespy_preparation__"}
            for index, cell in enumerate(notebook["cells"]):
                metadata = cell.get("metadata", {})
                if (
                    cell["cell_type"] != "code"
                    or metadata.get("genomespy", {}).get("chart")
                    or "jupyter-only" in metadata.get("tags", [])
                ):
                    continue
                log.info("%s: preparing cell %d", path.stem, index + 1)
                exec(
                    compile(
                        "".join(cell["source"]), f"{path}:cell {index + 1}", "exec"
                    ),
                    namespace,
                )
            signature = _preparation_digest(notebook)
            for name, target in prepared.items():
                target.parent.mkdir(parents=True, exist_ok=True)
                temporary = target.with_suffix(".partial.h5ad")
                namespace[name].write_h5ad(temporary, compression="gzip")
                temporary.replace(target)
                target.with_suffix(".sha256").write_text(
                    f"{signature}\n{_file_digest(target)}\n"
                )
                log.info(
                    "%s: %s; %.1f MB cached",
                    name,
                    namespace[name].shape,
                    target.stat().st_size / 1e6,
                )
            log.info("%s: prepared in %.1fs", path.stem, perf_counter() - started)


if __name__ == "__main__":
    log.addHandler(logging.StreamHandler())
    log.setLevel(logging.INFO)
    main()
