# `lc-fit` 课程运行环境配置

本仓库用于快速部署 JWST 凌星光变曲线构建与拟合所需的 Python / Conda 运行环境（`lc-fit`），推荐平台 **WSL / macOS / Linux**。

## 仓库内容

- `environment.yml`：跨平台 Conda 环境配置文件（包含 `batman`、`emcee`、`corner`、`exotic_ld`、`h5py`、`numpy`、`scipy`、`matplotlib`、`jupyterlab` 等）。
- `verify_env.py`：环境安装完成后的快速自检脚本。

## 安装步骤

前提：已安装 [Miniforge](https://github.com/conda-forge/miniforge)（推荐）或 [Miniconda](https://docs.conda.io/en/latest/miniconda.html) / Anaconda。

### 1. 拉取本仓库

```bash
git clone https://github.com/qlouyang/lc-fit-environment.git
cd lc-fit-environment
```

> 若未安装 `git`，也可直接点击本仓库页面右上角 **Code → Download ZIP** 下载并解压。

### 2. 创建并激活 `lc-fit` 环境

在终端中进入仓库目录后执行：

```bash
conda env create -f environment.yml
conda activate lc-fit
```

> **提示**：
> - 若国内网络下载较慢，可能需要换源。可先配置清华/中科大 `conda-forge` 镜像与 `pip` 镜像源后再创建环境。

### 3. 运行环境自检

```bash
python verify_env.py
```

看到 `All checks passed! The lc-fit environment is ready.` 即表示环境配置成功。

### 4. 在本环境下运行Jupyter notebook

将课程所需 Notebook 与数据解压到本地目录后（另行下载），任选以下方式运行：

- **JupyterLab**：在终端执行 `conda activate lc-fit` 后，进入课程文件夹运行 `jupyter lab`。
- **VS Code**：打开课程文件夹，在 `.ipynb` 右上角选择内核 **`lc-fit`**。
