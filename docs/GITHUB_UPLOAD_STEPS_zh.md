# GitHub 仓库创建与上传步骤

## 1. 建 GitHub 仓库

1. 登录 GitHub。
2. 点击右上角 `+`，选择 `New repository`。
3. Repository name 建议使用：
   - `EAF-SEL-diagnosis`
   - 或 `WLE-EUS-EAF-SEL`
4. Description 可写：
   - `Reproducibility materials for EUS-guided asymmetric fusion on CAD-SEL.`
5. 建议先选 `Private`，确认无误后再改成 `Public`。
6. 不要勾选自动生成 README，因为本文件夹里已经有 `README.md`。
7. 点击 `Create repository`。

## 2. 上传本地文件夹

最简单的方式：

1. 打开新建的 GitHub 仓库页面。
2. 点击 `uploading an existing file` 或 `Add file` -> `Upload files`。
3. 把本地文件夹 `EAF_SEL_reproducibility_package` 里的所有内容拖进去。
4. Commit message 写：
   - `Initial reproducibility package`
5. 点击 `Commit changes`。

更推荐的方式是用 Git 命令上传：

```bash
cd EAF_SEL_reproducibility_package
git init
git add .
git commit -m "Initial reproducibility package"
git branch -M main
git remote add origin https://github.com/YOUR_USER/YOUR_REPOSITORY.git
git push -u origin main
```

把 `YOUR_USER` 和 `YOUR_REPOSITORY` 换成你的 GitHub 用户名和仓库名。

## 3. 上传前检查

上传前确认不要包含这些内容：

- CAD-SEL 原始图片；
- 患者可识别信息；
- 大模型权重，例如 `.pth`；
- cached features，例如 `.npz`；
- 临时渲染图片和 Word 临时文件。

本文件夹里的 `.gitignore` 已经默认排除了这些类型。

## 4. 建 Release

仓库公开并检查无误后：

1. 打开 GitHub 仓库主页。
2. 点击右侧 `Releases`。
3. 点击 `Draft a new release`。
4. Tag 写 `v1.0.0`。
5. Release title 写 `Initial reproducibility package`。
6. 点击 `Publish release`。

## 5. 绑定 Zenodo 生成 DOI

如果期刊或导师希望有永久 DOI，可以继续做：

1. 登录 Zenodo。
2. 在 Zenodo 的 GitHub integration 页面授权 GitHub。
3. 找到你的仓库并打开归档开关。
4. 回到 GitHub，重新发布或更新一个 release。
5. Zenodo 会为这个 release 生成 DOI。
6. 把 DOI 填入论文 Data Availability Statement。

## 6. 更新论文里的 Data Availability

仓库公开后，把论文里的临时句子替换为 `docs/DATA_AVAILABILITY_TEMPLATE.md` 中的正式版本。

