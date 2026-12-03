"""Course plotting defaults and French number formatting for exported figures."""
from pathlib import Path
import re
import sys

from matplotlib.text import Text
from matplotlib.ticker import Formatter

SLIDES = Path(__file__).resolve().parent
sys.path.insert(0, str(SLIDES.parent.parent / "plot-common"))
import teaching_plot_utils as shared

shared.init(figures_dir=str(SLIDES / "figures"), env_file=str(SLIDES.parent / ".env"))
from teaching_plot_utils import *

__all__ = shared.__all__


def french_label(label):
    """Localize numeric labels while preserving source titles and dataset versions."""
    label = str(label)
    if label.lstrip().startswith(("Source", "PWT", "Penn World Table")):
        return label
    # TeX dimensions in labels must keep a period as their decimal marker.
    label = re.sub(r"(?<=\d)\.(?=\d+(?![\dA-Za-z]))", ",", label)
    return re.sub(r"(?<=\d)(?=\\%)", lambda _: r"\,", label)


class _FrenchTicks(Formatter):
    def __init__(self, original):
        self.original = original

    def format_ticks(self, values):
        return [french_label(label) for label in self.original.format_ticks(values)]

    def get_offset(self):
        return french_label(self.original.get_offset())

    def __call__(self, value, pos=None):
        return french_label(self.original(value, pos))


def save(fig, name):
    for label in fig.findobj(Text):
        label.set_text(french_label(label.get_text()))
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_formatter(_FrenchTicks(axis.get_major_formatter()))
            axis.set_minor_formatter(_FrenchTicks(axis.get_minor_formatter()))
    shared.save(fig, name)
