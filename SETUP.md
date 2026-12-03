# Ashu Sharma — Animated GitHub Profile

This package is customized for `ashubytes`. It preserves the supplied profile's animated SVG style and adapts the visible content to Ashu Sharma.

## Install
1. Open https://github.com/ashubytes/ashubytes
2. Upload all files and folders from this package to the repository root.
3. Keep the repository public and commit to `main`.
4. In GitHub, open **Settings → Actions → General → Workflow permissions** and enable **Read and write permissions**.
5. Open **Actions**, run **Generate contribution snake** once, then run **Update recent projects** once.

## Files
- `README.md`: profile layout and external image references.
- `assets/`: animated hero, open-to-work, trophy, orb, pipeline, architecture, divider and terminal SVGs.
- `.github/workflows/snake.yml`: creates the contribution snake on the `output` branch.
- `.github/workflows/update-readme.yml` and `scripts/update_readme.py`: refresh recent public repositories.

## Important
- The README claims 5X hackathon winner as requested. The three specifically named wins are listed; add the remaining two event names when you want them shown.
- The supplied profile source used CSS-animated SVG assets. GitHub displays these as external SVG images via `raw.githubusercontent.com`; animations depend on the GitHub rendering client and may be reduced by system motion preferences.
- Profile photo, bio, location and pinned repositories are managed separately in GitHub profile settings.
- Review the technology list and project descriptions before publishing; remove any skill you cannot confidently discuss.
