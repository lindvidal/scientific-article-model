"""PowerPoint (python-pptx) theme constants for the visual-identity skill."""

from pptx.dml.color import RGBColor


class Palette:
    """Editorial Científico & Tecnológico color palette."""

    # Light Mode
    PRIMARY = RGBColor(0x0F, 0x17, 0x2A)       # #0F172A Deep Slate
    PRIMARY_SOFT = RGBColor(0x1E, 0x29, 0x3B)  # #1E293B Slate 800
    SECONDARY = RGBColor(0xC2, 0x41, 0x0C)     # #C2410C Terracotta
    SECONDARY_SOFT = RGBColor(0xD9, 0x77, 0x06)  # #D97706 Warm Amber
    TERTIARY = RGBColor(0x0F, 0x76, 0x6E)      # #0F766E Deep Teal

    BG_LIGHT = RGBColor(0xFA, 0xF9, 0xF6)      # #FAF9F6 Off-white paper
    SURFACE_LIGHT = RGBColor(0xFF, 0xFF, 0xFF)  # #FFFFFF White
    TEXT_LIGHT = RGBColor(0x0F, 0x17, 0x2A)    # #0F172A
    MUTED_LIGHT = RGBColor(0x47, 0x55, 0x69)   # #475569
    BORDER_LIGHT = RGBColor(0xE2, 0xE8, 0xF0)  # #E2E8F0

    # Dark Mode
    BG_DARK = RGBColor(0x0B, 0x11, 0x20)       # #0B1120 Midnight Slate
    SURFACE_DARK = RGBColor(0x1E, 0x29, 0x3B)  # #1E293B
    TEXT_DARK = RGBColor(0xF1, 0xF5, 0xF9)     # #F1F5F9
    MUTED_DARK = RGBColor(0x94, 0xA3, 0xB8)    # #94A3B8
    SECONDARY_DARK = RGBColor(0xFB, 0x92, 0x3C)  # #FB923C
    TERTIARY_DARK = RGBColor(0x2D, 0xD4, 0xBF)   # #2DD4BF


class DataPalette:
    """Colour-blind friendly palettes for charts on light backgrounds."""

    OBSERVED = RGBColor(0x00, 0x00, 0x00)  # reserved for observed data

    MODELS = (
        RGBColor(0x00, 0x72, 0xB2),  # 1. blue
        RGBColor(0xE6, 0x9F, 0x00),  # 2. orange
        RGBColor(0x00, 0x9E, 0x73),  # 3. bluish green
        RGBColor(0xD5, 0x5E, 0x00),  # 4. vermillion
        RGBColor(0xCC, 0x79, 0xA7),  # 5. reddish purple
        RGBColor(0x56, 0xB4, 0xE9),  # 6. sky blue
        RGBColor(0x33, 0x22, 0x88),  # 7. indigo
        RGBColor(0x88, 0x22, 0x55),  # 8. wine
        RGBColor(0x66, 0x11, 0x00),  # 9. dark brown
        RGBColor(0x6F, 0x4E, 0x37),  # 10. coffee
    )

    RAIN = (  # YlGnBu: less to more rain
        RGBColor(0xFF, 0xFF, 0xCC),
        RGBColor(0xC7, 0xE9, 0xB4),
        RGBColor(0x7F, 0xCD, 0xBB),
        RGBColor(0x41, 0xB6, 0xC4),
        RGBColor(0x1D, 0x91, 0xC0),
        RGBColor(0x22, 0x5E, 0xA8),
        RGBColor(0x0C, 0x2C, 0x84),
    )

    ANOMALY = (  # BrBG: below, zero, above
        RGBColor(0x8C, 0x51, 0x0A),
        RGBColor(0xD8, 0xB3, 0x65),
        RGBColor(0xF6, 0xE8, 0xC3),
        RGBColor(0xF5, 0xF5, 0xF5),
        RGBColor(0xC7, 0xEA, 0xE5),
        RGBColor(0x5A, 0xB4, 0xAC),
        RGBColor(0x01, 0x66, 0x5E),
    )


class Fonts:
    """Typography hierarchy with safe Windows/Office fallbacks."""

    DISPLAY = "Fraunces"
    DISPLAY_FALLBACK = "Georgia"
    BODY = "Geist"
    BODY_FALLBACK = "Segoe UI"
    MONO = "Geist Mono"
    MONO_FALLBACK = "Consolas"
