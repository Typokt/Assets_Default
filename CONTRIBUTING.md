# Contributing to Assets Default

## Reproduce a problem

Open [index.html](index.html) in a browser and select the affected item. Include its title or the identifier after `#` in the address bar, the interface language, browser, viewport size, zoom level and exact steps. For a rendering problem, include a screenshot with private information removed.

## Edit the catalog

The distribution is self-contained. The library UI, styles and runtime live directly in `index.html`. The catalog is a gzip-compressed JSON object stored as base64 in the data script. The helper below uses the Python standard library.

```sh
python tools/catalog.py
python tools/catalog.py --unpack catalog.local.json
# Edit catalog.local.json locally.
python tools/catalog.py --pack catalog.local.json
python tools/catalog.py
```

- Keep existing item IDs stable. They connect saved favorites, history, search and deep links.
- Update the entry in `cat`, its matching `demos` record and the featured order in `picks` together. Keep the localized item arrays in the same order as `cat`.
- Keep the executable library offline. Preserve credits, licenses and the sandbox on preview frames.
- Submit the updated HTML and describe the change and tests in your pull request. Keep the unpacked working copy out of version control.

## Browser checks

1. Open the file offline in Chrome and Edge. Test desktop and narrow mobile layouts.
2. Change the language and reload. Search a title with **Ctrl + K** and a category with **Alt + K**. Test arrows, Enter and Esc.
3. Open **Gestor de projetos**. In its page selector choose **Rotina em foco**. Confirm the list stays inside the preview and closes independently of the viewer.
4. Check light and dark themes, gradients, zoom, full screen, pause, resume, comparison and favorites.
5. Reopen a downloaded HTML offline. Check that its controls still work and a 4K PNG measures 3840 × 2160.
6. For motion changes, measure actual draws or visual changes during playback and check the thumbnail stops on pointer exit. Record hardware, viewport and timing conditions.
