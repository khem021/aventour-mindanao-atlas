"""The one map projection used by the atlas.

Everything geographic in AvenTour is stored as latitude/longitude. Pixels are
derived -- here for the region outlines baked into registry.sql, and in
public/assets/map.js for the pins -- so the outlines and the pins can never
drift apart. Keep the three constants below in step with map.js.

    x = (longitude - LON0) * SCALE
    y = (LAT0 - latitude)  * SCALE

Equirectangular. At 7 deg N a degree of longitude is 0.993 of a degree of
latitude, so the squash is under a percent and not worth a cosine.

The window spans lon 119.2..126.8 and lat 4.2..10.5. The bounds are set by the
two extremes that actually exist in the registry rather than by a round number:
Loreto on Dinagat reaches 10.35 N and Sitangkai in the Sibutu group sits at
119.39 E, and an earlier window of 119.4..126.7 / 4.3..10.3 clipped both.
"""

LON0 = 119.2
LAT0 = 10.5
SCALE = 130.0

VIEW_W = 990
VIEW_H = 820


def px(lon: float, lat: float) -> tuple[float, float]:
    """Project one point, rounded to a tenth of a pixel."""
    return (round((lon - LON0) * SCALE, 1), round((LAT0 - lat) * SCALE, 1))


def path(points: list[tuple[float, float]]) -> str:
    """A closed SVG subpath through (lon, lat) points."""
    if not points:
        return ""
    out = []
    for i, (lon, lat) in enumerate(points):
        x, y = px(lon, lat)
        out.append(f"{'M' if i == 0 else 'L'} {x},{y}")
    out.append("Z")
    return " ".join(out)


def blob(lon: float, lat: float, rx: float, ry: float | None = None,
         rotate: float = 0.0) -> str:
    """A closed octagonal subpath standing in for an island.

    rx/ry are radii in degrees; an octagon reads as an island at this scale and
    keeps every region outline a single `d` attribute.
    """
    import math
    ry = rx if ry is None else ry
    pts = []
    for k in range(8):
        a = math.radians(rotate + k * 45.0)
        pts.append((lon + rx * math.cos(a), lat + ry * math.sin(a)))
    return path(pts)


def multipath(*parts: str) -> str:
    """Join subpaths into one `d` attribute."""
    return " ".join(p for p in parts if p)
