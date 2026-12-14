# BrainChop：浏览器内脑部 MRI 分割

[在线演示](https://main1536.github.io/brainchop-dev/) · [原版网站](https://brainchop.org/) · [上游源码](https://github.com/neuroneural/brainchop)

## 项目出处与署名

- **上游项目：** [neuroneural/brainchop](https://github.com/neuroneural/brainchop)，本仓库基于上游提交 [`466cced`](https://github.com/neuroneural/brainchop/commit/466ccedc845fe9624289f5a0f005287060c4f0b3)。
- **源码版权：** © 2024–2026 spikedoanz、Sergey Plis，按上游 [MIT LICENSE](LICENSE) 署名。
- **原始软件论文作者：** Mohamed Masoud、Farfalla Hu、Sergey Plis。论文见 [JOSS（2023）](https://doi.org/10.21105/joss.05098)。
- **本仓库维护与部署：** [main1536](https://github.com/main1536)。这是基于开源项目的独立部署，不是官方站点。

## 功能

BrainChop 可在浏览器内进行三维脑部 MRI 可视化、脑组织分割和去颅骨处理。应用使用 [@brainchop/core](https://www.npmjs.com/package/@brainchop/core) 执行推理，使用 [NiiVue](https://github.com/niivue/niivue) 显示切片和三维体数据。影像处理在本机浏览器内进行，无需把扫描数据上传到服务器。

| 模型 | 用途 |
| --- | --- |
| `mindgrab` | 多模态去颅骨、提取脑蒙版 |
| `mindmap` | 皮层下结构和组织分割 |
| `pve` | 估计灰质、白质、脑脊液体积分数（实验功能） |
| `mindsnap` | Desikan–Killiany 图谱分区 |
| `mindmap-fast` | 更轻量的皮层下结构分割 |

> 仅供研究与教学，不用于临床诊断。建议先用应用自带的公开样例体验。GitHub Pages 不提供多线程 CPU WASM 所需的跨源隔离响应头；需要该功能时请在本机运行。

## 本地运行与测试

```bash
npm ci
npm run dev         # 启动本地开发服务器
npm run build       # 生成 dist/
npm run test:unit   # 运行单元测试
npm run test:e2e    # 运行 Playwright 浏览器端到端测试
```

也可以构建后运行 `python serve.py 5601 --open`，在本机用带跨源隔离响应头的静态服务器打开页面。

### URL 参数

- `?model=mindgrab`：页面加载时运行指定模型，也可填 `mindmap`、`pve`、`mindsnap` 或 `mindmap-fast`。
- `?backend=auto|webgpu|webgl2|cpu`：选择推理后端。
- `?webgpuMode=auto|standard|low-memory|recalibrate`：选择 WebGPU 内存策略。
- `?viewer=webgl2|webgpu`：选择 NiiVue 渲染后端。
- `?ct=1`、`?comply=1`、`?border=<mm>`、`?legacyCleanup=1`：可选的前处理或后处理参数。

## 相关项目与论文

- [BrainChop Core / CLI / Python](https://github.com/neuroneural/brainchop-core) · [MindGrab 模型](https://huggingface.co/neuroneural/mindgrab) · [Hugging Face 演示](https://huggingface.co/spaces/neuroneural/mindgrab)
- [Brainchomp](https://github.com/neuroneural/brainchomp)：小鼠和大鼠脑 MRI 工具；[BrainChop v3 归档](https://github.com/neuroneural/brainchop-legacy)：旧版 TensorFlow.js 模型及仓库历史。
- **BrainChop 平台论文：** Sergey M. Plis、Mohamed Masoud、Farfalla Hu、Taylor Hanayik、Satrajit S. Ghosh、Chris Drake、Roger Newman-Norlund、Christopher Rorden。[Aperture Neuro（2024）](https://doi.org/10.52294/001c.123059)
- **MindGrab 论文：** Armina Fani、Mike Doan、Isabelle Le、Alex Fedorov、Malte Hoffmann、Chris Rorden、Sergey Plis。[NeuroImage（2026）](https://doi.org/10.1016/j.neuroimage.2026.122074)
- **BrainChop 原始软件论文：** Mohamed Masoud、Farfalla Hu、Sergey Plis。[JOSS（2023）](https://doi.org/10.21105/joss.05098)

原始版权和许可证正文保留在 [LICENSE](LICENSE)。

