import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pytest
from maths_lib.plotting import matrix_heatmap, plot_transformed_shape

matplotlib.use("Agg")


@pytest.mark.parametrize(
    ("data", "expected_cmap", "expected_clim"),
    [
        ([[1, 2], [3, 4]], "Blues", (0, 8)),
        ([[-1, 2], [3, -4]], "RdBu_r", (-4, 4)),
        ([[0, 0], [0, 0]], "Blues", (0, 2)),
    ],
)
def test_matrix_heatmap_colour_scale(data, expected_cmap, expected_clim):
    """Verify the colourmap and scale follow the heatmap convention."""
    _, ax = plt.subplots()
    matrix_heatmap(ax, data, "title")
    image = ax.get_images()[0]
    assert image.get_cmap().name == expected_cmap
    assert image.get_clim() == expected_clim
    assert ax.get_title() == "title"
    assert len(ax.texts) == 4
    plt.close("all")


def test_matrix_heatmap_treats_rounding_noise_as_zero():
    """Verify noise neither switches the colourmap nor appears in the labels."""
    _, ax = plt.subplots()
    matrix_heatmap(ax, [[1, -1.11e-16], [1.11e-16, 1]], "title")
    assert ax.get_images()[0].get_cmap().name == "Blues"
    assert [text.get_text() for text in ax.texts] == ["1", "0", "0", "1"]
    plt.close("all")


def test_matrix_heatmap_labels_contrast_with_their_cells():
    """Verify labels are white on the darkest cells and black on the palest."""
    _, ax = plt.subplots()
    matrix_heatmap(ax, [[-4, 0], [4, 0]], "title")
    assert [text.get_color() for text in ax.texts] == [
        "white",
        "black",
        "white",
        "black",
    ]
    plt.close("all")


def test_plot_transformed_shape_closes_and_transforms_the_shape():
    """Verify the matrix is applied and the outline returns to its first point."""
    _, ax = plt.subplots()
    square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
    plot_transformed_shape(ax, 2 * np.eye(2), square, "red", "scaled")
    xs, ys = ax.get_lines()[0].get_data()
    assert list(xs) == [0, 2, 2, 0, 0]
    assert list(ys) == [0, 0, 2, 2, 0]
    plt.close("all")


@pytest.mark.parametrize("data", [[], [[]], [1, 2], [[[1, 2]]]])
def test_matrix_heatmap_rejects_empty_or_non_2d_data(data):
    """Verify non-2D or empty inputs raise ValueError."""
    _, ax = plt.subplots()
    with pytest.raises(ValueError, match="non-empty 2D array"):
        matrix_heatmap(ax, data, "invalid")
    plt.close("all")


@pytest.mark.parametrize("bad_value", [np.nan, np.inf, -np.inf])
def test_matrix_heatmap_rejects_non_finite_values(bad_value):
    """Verify NaN and infinite entries raise ValueError."""
    _, ax = plt.subplots()
    with pytest.raises(ValueError, match="finite"):
        matrix_heatmap(ax, [[1.0, bad_value], [0.0, 2.0]], "invalid")
    plt.close("all")


@pytest.mark.parametrize(
    ("matrix", "shape"),
    [
        (np.eye(3), [[0, 1], [0, 1]]),
        (np.eye(2), [[0, 1, 2]]),
        (np.eye(2), np.empty((2, 0))),
        ([[1, np.nan], [0, 1]], [[0, 1], [0, 1]]),
        (np.eye(2), [[0, np.inf], [0, 1]]),
    ],
)
def test_plot_transformed_shape_rejects_invalid_inputs(matrix, shape):
    """Verify invalid matrix/shape dimensions or non-finite values raise ValueError."""
    _, ax = plt.subplots()
    with pytest.raises(ValueError):
        plot_transformed_shape(ax, matrix, shape, "red", "invalid")
    plt.close("all")
