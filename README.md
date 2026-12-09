# `lc-fit` 课程运行环境配置

本仓库用于快速复现 JWST 凌星光变曲线构建与拟合课程所需的 Python / Conda 运行环境（`lc-fit`），跨平台支持 **Windows / macOS（Intel & Apple Silicon）/ Linux**。

> 课程数据与 Jupyter Notebook 文件将通过课程网盘另行发放，本仓库仅包含环境配置文件与自检脚本。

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

在终端（Windows 请使用 **Miniforge Prompt** 或 **Anaconda Prompt**）中进入仓库目录后执行：

```bash
conda env create -f environment.yml
conda activate lc-fit
```

> **提速提示**：
> - 若已安装 `mamba`（Miniforge 自带），可将上面第一行替换为 `mamba env create -f environment.yml`，速度会明显更快。
> - 若国内网络下载较慢，可先配置清华/中科大 `conda-forge` 镜像与 `pip` 镜像源后再创建环境。

### 3. 运行环境自检

```bash
python verify_env.py
```

看到 `All checks passed! The lc-fit environment is ready.` 即表示环境配置成功。

### 4. 打开课程 Notebook

将课程网盘中的 Notebook 与数据解压到本地目录后，任选以下方式运行：

- **JupyterLab**：在终端执行 `conda activate lc-fit` 后，进入课程文件夹运行 `jupyter lab`。
- **VS Code**：打开课程文件夹，在 `.ipynb` 右上角选择内核 **`lc-fit`**。

## 常见问题

- **为什么不能直接用 `pip install batman-package`？**  
  Windows 端通过 `pip` 安装 `batman-package` 常因缺少 C 编译器而报错；本仓库的 `environment.yml` 已配置从 `conda-forge` 安装预编译版本，无需本地编译。
- **为什么锁定了 `setuptools<81`？**  
  `exotic-ld==3.2.0` 仍依赖 `pkg_resources` 模块，新版 `setuptools>=82` 已移除该模块，锁定版本可避免导入报错。
