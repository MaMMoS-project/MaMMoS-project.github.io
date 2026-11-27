"""Tests of the calculations and formatting in tools/generate_materials.py."""

import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import generate_materials as gm  # noqa: E402


def cif(a, b, c, alpha, beta, gamma):
    """Return the cell lines of a CIF; values may be strings such as "5.7192(9)"."""
    return (f"_cell_length_a {a}\n_cell_length_b {b}\n_cell_length_c {c}\n"
            f"_cell_angle_alpha {alpha}\n_cell_angle_beta {beta}\n_cell_angle_gamma {gamma}\n")


def test_cell_row_cubic():
    assert gm.cell_row(cif(2, 2, 2, 90, 90, 90)) == ["2 Å, 2 Å, 2 Å", "90°, 90°, 90°", "8.00 Å³"]


def test_cell_row_hexagonal():
    # V = a² c sin(120°)
    assert gm.cell_row(cif(4.803, 4.803, 7.739, 90, 90, 120))[2] == "154.61 Å³"


def test_cell_row_triclinic_volume_matches_determinant():
    vectors = np.array([[5.1, 0.0, 0.0], [1.3, 4.7, 0.0], [0.9, -1.2, 6.3]])
    lengths = np.linalg.norm(vectors, axis=1)
    angle = lambda i, j: np.degrees(np.arccos(vectors[i] @ vectors[j] / (lengths[i] * lengths[j])))  # noqa: E731
    row = gm.cell_row(cif(*lengths, angle(1, 2), angle(0, 2), angle(0, 1)))
    assert row[2] == f"{abs(np.linalg.det(vectors)):.2f} Å³"


def test_cell_row_ignores_uncertainty():
    assert gm.cell_row(cif("5.7192(9)", "5.7192(9)", "5.7192(9)", 90, 90, 90))[0] == "5.7192 Å, 5.7192 Å, 5.7192 Å"


@pytest.mark.parametrize("name, rst", [
    ("Fe3Y", "Fe\\ :sub:`3`\\ Y"),
    ("Co2Fe2", "Co\\ :sub:`2`\\ Fe\\ :sub:`2`"),
    ("Fe2.33Ta0.67Y", "Fe\\ :sub:`2.33`\\ Ta\\ :sub:`0.67`\\ Y"),
    ("Fe16N2_exp_str", "Fe\\ :sub:`16`\\ N\\ :sub:`2` (exp str)"),
])
def test_formula_rst(name, rst):
    assert gm.formula_rst(name) == rst


def test_join_numbers():
    assert gm.join_numbers([90.0, 90.0, 120.0], "°") == "90°, 90°, 120°"
    assert gm.join_numbers([4.80300, 1.234567], " Å") == "4.803 Å, 1.2346 Å"


def test_binder_table_merges_temperatures():
    run = lambda t, u: SimpleNamespace(T=SimpleNamespace(value=np.array(t)), U_L=SimpleNamespace(value=np.array(u)))  # noqa: E731
    html = gm.binder_table([("MC_1", run([10.0, 20.0], [0.6, 0.5])), ("MC_2", run([20.0, 30.0], [0.4, 0.3]))])
    assert "<tr><td>10</td><td>0.6</td><td></td></tr>" in html
    assert "<tr><td>20</td><td>0.5</td><td>0.4</td></tr>" in html
    assert "<tr><td>30</td><td></td><td>0.3</td></tr>" in html
