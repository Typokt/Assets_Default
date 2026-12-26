<div align="center">

# Assets Default

**An offline library of 1,600 interactive UI examples in one HTML file.**

[Download the library](https://github.com/Typokt/Assets_Default/raw/refs/heads/main/index.html) · [Quick start](#quick-start) · [Export formats](#export-formats) · [Português](docs/README.pt-BR.md)

</div>

![Assets Default showing six examples in the English grid with search and navigation in the sidebar](docs/images/library.png)

## Quick start

1. [Download index.html](https://github.com/Typokt/Assets_Default/raw/refs/heads/main/index.html) and open the saved file in Chrome or Edge. If GitHub displays the source, use **Download raw file**. No install, server or account is required.
2. Select a language in the upper-right corner. The library opens in Brazilian Portuguese by default. English, Spanish, French and German are also available.
3. Press **Alt + K**, type `buttons` and press **Enter** to browse buttons. For a specific example, press **Ctrl + K**, type `Orbital disc` and press **Enter**.
4. Hover over a card to preview its motion. Open it to change the palette, compare variants or try the controls. On touch screens, tap a card.
5. Choose an export size, then select **Save HTML** for a working example or **Save PNG** for a still frame.

To share the entire library, send the single `index.html` file. To share one customized example, send its exported HTML. Favorites, history and preferences stay in the browser when local storage is available.

## What's inside

| Collection | Items | Try it for |
| --- | ---: | --- |
| Motion | 657 | Text effects, animated backgrounds, particles and transitions |
| Components | 637 | Buttons, forms, charts, navigation and AI interfaces |
| Blocks and sections | 143 | Hero sections, feature grids, pricing and footers |
| Screens | 79 | Dashboards, onboarding and app layouts |
| Illustrations | 55 | Interactive objects and scenes |
| Templates | 28 | Landing pages and multi-view concepts |
| Tools | 1 | Component search |
| **Total** | **1,600** | **42 categories** |

An additional 53 **Clean** variants are available inside their original entries. The interface, catalog titles and descriptions follow your language selection. The examples retain their original copy, often in Portuguese, to preserve layouts and behavior.

## Preview and customize

![Orbital disc in the dark viewer with the Ocean gradient, playback controls and export settings](docs/images/preview.png)

- **Colors** changes the library palette. In a preview, customize an individual item or keep it linked to page colors.
- **Compare** opens two selected items side by side. Use the shared controls to pause or restart them.
- **Favorites** collects bookmarked items. Select **Download selection** to export a ZIP with an index and included notices.
- **Full screen** uses the available display resolution. Press **Esc** to return. Zoom and pan are available for inspecting details.

### Illustrated portraits

![Six original vector portraits](docs/images/portraits.svg)

Open **Illustrations** and search for `Rostos ilustrados`. Use the arrows or swipe to browse six original portraits. Enter a name to generate a repeatable face, then select **Save SVG**. Leave the field empty to save the portrait on display. The generator works locally and keeps the name out of the SVG.

## Export formats

| Format | What you get |
| --- | --- |
| HTML | A self-contained interactive example with the chosen appearance |
| Embed | A responsive HTML snippet for a page that allows inline scripts and iframes |
| PNG | A still image of the current state. Pause first to choose a frame |
| TSX | Editable React source where provided |
| SVG | Vector export for supported avatars |
| ZIP | Selected favorites, available source variants and license notices |

**Full HD** (1920 × 1080), **QHD** (2560 × 1440) and **4K UHD** (3840 × 2160) are available for HTML rendering and PNG output. The drawing keeps its original aspect ratio, so margins can appear. HTML stays interactive at the size of its container. PNG exports a single frame.

### Using an example with an AI coding assistant

Export the example you want and attach the resulting HTML to your request. Include the target framework, layout constraints and design tokens.

> Integrate the attached example into my existing page. Keep its timing, pointer interactions and keyboard controls. Use my project's color tokens and preserve the included attribution.

## Keyboard reference

| Key | Action |
| --- | --- |
| **Ctrl + K** or **/** | Search by name or keyword |
| **Alt + K** | Search types and categories in Shortcuts |
| **↑** / **↓**, **Enter** | Navigate matches and apply a shortcut |
| **←** / **→** | Move between items in the viewer |
| **Esc** | Dismiss a menu, exit full screen or close the viewer |

## Runtime and verification

The library ships with embedded assets and a compressed catalog. Previews run in sandboxed frames. The grid mounts items near the viewport and pauses idle examples. Active scripted motion thumbnails target 24 FPS. Full previews and standalone motion exports target 60 FPS. Device load, refresh rate, browser settings and scene complexity affect the result. Typing and stepped effects keep their intended timing.

The examples use sample data. Connect your own services and review accessibility and permissions before shipping a component in production.

To check the catalog locally with Python 3.10 or newer, run `python tools/catalog.py`. See [Contributing](CONTRIBUTING.md) for data editing and browser checks.

## Credits

This distribution includes third-party code, fonts, icons and artwork. Keep the applicable [third-party notices](docs/THIRD_PARTY_NOTICES.txt) when reusing files.
