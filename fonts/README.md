# 🅰️ Fonts

**[Dank Mono](https://dank.sh)** — Regular, Italic, Bold — a former terminal font of the stack, still
installed for editors and apps that want it. The terminal font now is **Maple Mono NF**, a Rex GUI
setting (Settings › Terminal › Typography) saved to [`rex/settings.plist`](../rex/settings.plist) and
installed by the Brewfile (`font-maple-mono-nf`).

- **Files:** [`*.otf`](.) → copied to `~/Library/Fonts` (macOS) · `~/.local/share/fonts` (Linux)
- **Validate:** open Font Book (macOS) and confirm *Dank Mono* is listed after install
- **Feature:** `F-TERM-002` · **Upstream:** <https://dank.sh>

---

`install.sh` copies these into the OS font directory on setup (`~/Library/Fonts` on macOS,
`~/.local/share/fonts` on Linux), **skipping any already installed**. They're *copied*, not symlinked,
so Font Book and other tools pick them up and a moved repo won't break them — which also means
`install.sh --prune` does not manage them.

Icon glyphs come from a **Nerd Font**: Maple Mono NF carries them itself, and the Brewfile also
installs `font-symbols-only-nerd-font` and `font-jetbrains-mono-nerd-font` as fallbacks. Dank Mono
carries no icons.

## License

Dank Mono is a **commercial font** by Phil Pluckthun, purchased from <https://dank.sh>. The copy here
is the repository owner's licensed copy, kept for personal convenience. **Do not redistribute** — if
you want Dank Mono, buy your own license. The stack no longer needs it: the terminal runs on the
free Maple Mono NF, so you can skip this folder.

---

> Part of [terminal-stack](../README.md) · usage [guide](../docs/guide.md) · setup [install](../docs/install.md).
