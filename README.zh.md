[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# Open Humanity Hub

一个开源网络目录与公益数据验证工具集，汇集有助于人类进步的公民科学、人道主义制图、分布式计算、开放知识以及气候·健康项目。

## 仓库构成

- **网络目录（`src/`、`data/initiatives.json`、`index.html`）**：基于 TypeScript + Vite 的静态项目探索·筛选 Web 应用
- **Geo Fold Audit（`tools/geo-fold-audit/`）**：审计空间交叉验证（CV）划分的地理迁移距离（W1 / 最近距离分布）的 Python CLI 及实验工具（详细用法请参阅 [tools/geo-fold-audit/README.md](./tools/geo-fold-audit/README.md)）

## 网络目录快速开始

```bash
npm ci
npm run dev
```

### 网络目录验证与构建

```bash
npm run lint
npm test
npx tsc --noEmit
npm run build
```

## Geo Fold Audit（`tools/geo-fold-audit/`）

仅使用标准库的 Python 3.10+ 工具，以 JSON 输出交叉验证划分与预测目标网格之间的空间距离分布差异。

```bash
python tools/geo-fold-audit/geo_fold_audit.py \
  tools/geo-fold-audit/samples.csv \
  tools/geo-fold-audit/targets.csv \
  --folds interleaved grouped --radii 10
```

### Python 工具测试与代码检查

```bash
cd tools/geo-fold-audit
python -m unittest discover -v
ruff check .
```

## 首次 GitHub 部署与发布流程

1. 在本地安装依赖并验证后，创建首次提交。
   ```bash
   git init -b main
   npm ci
   npm run lint && npm test && npm run build
   git add .
   git commit -m "chore: initialize open-humanity-hub"
   ```
2. 创建 GitHub 仓库并推送到 `main` 分支。
3. 将仓库的 **Settings → Pages → Build and deployment → Source** 设置为 **GitHub Actions**。
4. 要发布首个版本，请推送标签。
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```

## 贡献方法

详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 许可证

本项目可根据用户选择使用以下两种许可证之一（`MIT OR Apache-2.0`）。

- [MIT License](./LICENSE-MIT)
- [Apache License, Version 2.0](./LICENSE-APACHE)
