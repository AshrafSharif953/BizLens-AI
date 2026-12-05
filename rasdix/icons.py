"""Small inline SVG icons.

No icon font, no CDN, no download: the shapes are inline SVG so they draw on a machine with no
internet, take the colour of the text around them, and mirror correctly in Arabic.
"""
from __future__ import annotations

_S = ('<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
      'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

_SHAPES = {
    "upload": '<path d="M12 16V4"/><path d="M7 9l5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>',
    "clean": '<path d="M12 3l1.6 4.4L18 9l-4.4 1.6L12 15l-1.6-4.4L6 9l4.4-1.6z"/><path d="M18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8z"/>',
    "chart": '<path d="M4 20V6"/><path d="M4 20h16"/><rect x="7" y="12" width="3" height="5" rx="1"/><rect x="12" y="8" width="3" height="9" rx="1"/><rect x="17" y="10" width="3" height="7" rx="1"/>',
    "ask": '<path d="M20 15a3 3 0 0 1-3 3H9l-4 3v-4a3 3 0 0 1-1-2.2V7a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3z"/><path d="M8.5 10.5h7"/><path d="M8.5 13.5h4"/>',
    "report": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M10 12h6"/><path d="M10 16h4"/>',
    "lock": '<rect x="4.5" y="10" width="15" height="10" rx="2.5"/><path d="M8 10V7.5a4 4 0 0 1 8 0V10"/><path d="M12 14v2.5"/>',
    "eye": '<path d="M2.5 12S6 6.5 12 6.5 21.5 12 21.5 12 18 17.5 12 17.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    "arrow": '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
}

# icons that point somewhere must flip when the page reads right to left
_DIRECTIONAL = {"arrow"}


def icon(name: str, cls: str = "bl-ic") -> str:
    body = _SHAPES.get(name, _SHAPES["chart"])
    svg = _S.format(cls=cls, body=body)
    if name in _DIRECTIONAL:
        svg = svg.replace('<svg class="', '<svg data-dir="1" class="', 1)
    return svg


def names() -> list[str]:
    return sorted(_SHAPES)
