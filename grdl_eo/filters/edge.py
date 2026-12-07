# -*- coding: utf-8 -*-
"""
Edge and Spatial Enhancement Filters — Compatibility Re-exports from ``grdl``.

Generic edge/spatial filters now live in ``grdl.image_processing.filters.edge``.
Re-exported here for backwards compatibility with ``grdl_eo.filters``.
"""

from grdl.image_processing.filters.edge import (
    HighPassFilter,
    LaplacianFilter,
    SobelFilter,
    UnsharpMaskFilter,
)

__all__ = [
    "HighPassFilter",
    "LaplacianFilter",
    "SobelFilter",
    "UnsharpMaskFilter",
]
