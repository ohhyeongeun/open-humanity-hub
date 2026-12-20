[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# Open Humanity Hub

An open-source web directory and collection of public-interest data validation tools curating citizen science, humanitarian mapping, distributed computing, open knowledge, and climate and health projects that contribute to human advancement.

## Repository Layout

- **Web directory (`src/`, `data/initiatives.json`, `index.html`)**: A static project exploration and filtering web app based on TypeScript + Vite
- **Geo Fold Audit (`tools/geo-fold-audit/`)**: A Python CLI and experimentation tool that audits the geographic transfer distance (W1 / nearest-distance profile) of spatial cross-validation (CV) splits (for detailed usage, see [tools/geo-fold-audit/README.md](./tools/geo-fold-audit/README.md))

## Web Directory Quick Start

```bash
npm ci
npm run dev
```

### Web Directory Validation and Build

```bash
npm run lint
npm test
npx tsc --noEmit
npm run build
```

## Geo Fold Audit (`tools/geo-fold-audit/`)

A Python 3.10+ tool using only the standard library; it outputs, as JSON, the difference in spatial distance distribution between cross-validation splits and the prediction target grid.

```bash
python tools/geo-fold-audit/geo_fold_audit.py \
  tools/geo-fold-audit/samples.csv \
  tools/geo-fold-audit/targets.csv \
  --folds interleaved grouped --radii 10
```

### Python Tool Tests and Lint

```bash
cd tools/geo-fold-audit
python -m unittest discover -v
ruff check .
```

## First GitHub Deployment and Release Procedure

1. Install dependencies locally, validate, and create the first commit.
   ```bash
   git init -b main
   npm ci
   npm run lint && npm test && npm run build
   git add .
   git commit -m "chore: initialize open-humanity-hub"
   ```
2. Create a GitHub repository and push to the `main` branch.
3. Set the repository's **Settings → Pages → Build and deployment → Source** to **GitHub Actions**.
4. To publish the first release, push a tag.
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```

## How to Contribute

See [CONTRIBUTING.md](./CONTRIBUTING.md) for details.

## License

This project may be used under either of the two licenses below, at the user's choice (`MIT OR Apache-2.0`).

- [MIT License](./LICENSE-MIT)
- [Apache License, Version 2.0](./LICENSE-APACHE)
