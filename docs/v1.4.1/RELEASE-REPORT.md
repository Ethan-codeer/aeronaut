# AERONAUT V1.4.1 — Beyond the White

本版精修八款数字机库客机的驾驶舱风挡，按机型校核发动机与翼面位置，并新增独立航司涂装。现有两档网格、按需查看器、百科页和博物馆沿用原站。
[几何审查与同机位对比](GEOMETRY-REVIEW.md) · [UV 与权利标准](LIVERY-STANDARD.md) · [测试方法与边界](QA.md) · [来源与候选](SOURCES.md)

## 涂装目录与权利

首批候选共 32 项。9 套通过机型、时期和权利核验，覆盖 7 款机型。其余 23 项保留来源和待核实原因。C919 的三项候选仍待分发权利审核，现有中性展示涂装可继续使用。787-9 的全日空候选因参考构型存在发动机差异保留为源稿，现有正式涂装为加拿大航空。

正式纹理的可编辑 SVG 和机型 UV 模板位于 `assets/liveries/`，完整来源、权利依据、校验值和体积在同名 `public/liveries/<机型>/<航司>/manifest.json`。涂装源图独立于 CC0 几何资产，航司商标仍归各自权利人。研究参考照片仅用于核对外观。

## 网页资源与运行

- 每机型仅两档正式 GLB，保持白色中性展示。几何和母版沿用 `public/models/digital-hangar/` 与 `assets/digital-hangar/`。V1.3 的 `data/atlas-models.json` 仍保留历史资源和原创概念配色，现代几何以 `data/digital-hangar.json` 为准。
- 左右机身、尾翼及发动机两侧使用独立 UV 岛。机翼金属、进气唇口、橡胶、窗户和结构材质维持原有参数。网页只加载选中航司的一张 Base Color。glTF 方向使用 `flipY=false`，Base Color 按 sRGB 解读。
- Balanced 使用 2048×1024，Ultra 使用 4096×2048。按 RGBA 和完整 mipmap 链估算，每张纹理约 10.67 MiB 和 42.67 MiB。无常驻纹理缓存。切换时新旧纹理会短时共存，替换后释放旧 GPU 纹理和解码对象；关闭则取消未完成的请求。
- 每次涂装切换保留同一 WebGLRenderer、GLB、相机和旋转状态。失败时保留上一个外观。真实涂装和原创概念分别标识，几何精度切换保留已选择的航司。
- 涂装故事页与 3D Explorer 双向链接。有效分享链接可恢复机型、航司和精度。博物馆已有照片继续显示原授权署名，新档案可使用 Blender 渲染。

## 文件与性能数据

| 机型 | Balanced 三角面 | Balanced GLB | Ultra 三角面 | Ultra GLB | GLB 绘制基元 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Airbus A320neo | 74,760 | 0.77 MiB | 174,904 | 1.74 MiB | 30 / 30 |
| Airbus A350-900 | 108,304 | 1.08 MiB | 261,402 | 2.49 MiB | 33 / 33 |
| Airbus A380-800 | 174,072 | 1.65 MiB | 394,384 | 3.69 MiB | 33 / 33 |
| Boeing 737 MAX 8 | 78,440 | 0.83 MiB | 181,336 | 1.84 MiB | 30 / 30 |
| Boeing 747-8 Intercontinental | 147,116 | 1.45 MiB | 341,800 | 3.30 MiB | 31 / 31 |
| Boeing 787-9 Dreamliner | 98,200 | 1.00 MiB | 235,032 | 2.29 MiB | 31 / 31 |
| COMAC C919 | 75,962 | 0.79 MiB | 179,230 | 1.78 MiB | 31 / 31 |
| Embraer E195-E2 | 76,620 | 0.78 MiB | 181,818 | 1.77 MiB | 31 / 31 |

| 机型与涂装 | 2K WebP | 4K WebP | 渲染与资源清单 |
| --- | ---: | ---: | --- |
| 737-max-8 · Icelandair | 52,868 B | 112,666 B | [展示图](../../public/liveries/737-max-8/icelandair/preview.webp) · [清单](../../public/liveries/737-max-8/icelandair/manifest.json) |
| 747-8i · Lufthansa | 25,360 B | 60,018 B | [展示图](../../public/liveries/747-8i/lufthansa/preview.webp) · [清单](../../public/liveries/747-8i/lufthansa/manifest.json) |
| 747-8i · Korean Air | 25,626 B | 58,874 B | [展示图](../../public/liveries/747-8i/korean-air/preview.webp) · [清单](../../public/liveries/747-8i/korean-air/manifest.json) |
| 787-9 · Air Canada | 24,962 B | 59,356 B | [展示图](../../public/liveries/787-9/air-canada/preview.webp) · [清单](../../public/liveries/787-9/air-canada/manifest.json) |
| a320neo · easyJet | 48,642 B | 109,618 B | [展示图](../../public/liveries/a320neo/easyjet/preview.webp) · [清单](../../public/liveries/a320neo/easyjet/manifest.json) |
| a350-900 · Lufthansa | 26,184 B | 61,782 B | [展示图](../../public/liveries/a350-900/lufthansa/preview.webp) · [清单](../../public/liveries/a350-900/lufthansa/manifest.json) |
| a380-800 · Lufthansa | 28,226 B | 66,210 B | [展示图](../../public/liveries/a380-800/lufthansa/preview.webp) · [清单](../../public/liveries/a380-800/lufthansa/manifest.json) |
| e195-e2 · KLM Cityhopper | 36,640 B | 83,024 B | [展示图](../../public/liveries/e195-e2/klm-cityhopper/preview.webp) · [清单](../../public/liveries/e195-e2/klm-cityhopper/manifest.json) |
| e195-e2 · Porter Airlines | 157,428 B | 384,182 B | [展示图](../../public/liveries/e195-e2/porter-airlines/preview.webp) · [清单](../../public/liveries/e195-e2/porter-airlines/manifest.json) |

GLB 绘制基元是模型导出统计。页面诊断同时计入网格与渲染场景的调用，另列模型下载、涂装载入时间和纹理解码内存估算。单个文件远小于 GitHub 的 100 MiB 普通文件上限。Sites 静态包只包含网站公开所需的文件，Blender 母版、可编辑图稿和几何对比图保存在 GitHub。

## 可复现命令

使用 Blender 4.3.2、Node 22 与锁定依赖。下面以 A320neo 为例。

```sh
npm ci
bash scripts/digital-hangar/build-aircraft.sh a320neo
node scripts/digital-hangar/index.mjs
node scripts/digital-hangar/livery/pack.mjs prepare a320neo
blender -b -t 2 --python-exit-code 1 --python scripts/digital-hangar/livery/render_review.py -- \
  a320neo --master assets/digital-hangar/a320neo.blend \
  --output public/liveries/a320neo/easyjet --mode livery \
  --texture public/liveries/a320neo/easyjet/basecolor-4k.webp
node scripts/digital-hangar/livery/pack.mjs catalog
node scripts/digital-hangar/verify.mjs --blender blender
node scripts/digital-hangar/livery/verify.mjs
```

`render_review.py --mode details --review-spec <基线机型参数>.json` 可对两份同机型母版生成一致机位的风挡和短舱近景。基线母版与参数保留在 `v1.4.0` 标签。完整 Base Color 纹理、预览、尺寸和字节数分别在每套纹理的 manifest 中。

## 真机验证

**Device verification pending.** Chromium 与 Linux WebKit 的触控视口测试见 QA 记录。真实 iPad Pro A12X 可打开下方生产站入口，选择一种航司涂装，连续切换白模与航司外观，比较 2K 与 4K 后切回 Balanced，再运行查看器诊断的五秒测试。记录设备型号、iPadOS、帧率、纹理内存估算和触控表现。

[原 Sites 数字机库](https://aeronaut-v1.ycwang1110.chatgpt.site/lab/3d-explorer)

## 回滚

V1.4.0 标签对应 GitHub 提交 `81bbb2469a26a214ca08cc027f7d149465f4f040`。Sites 旧稳定版本为 12，版本 ID 为 `appgprj_6ada268b654c8191b201e4eb06f67da7~appgver_bbb0a078d06481919b73b1083aaad90e`。重新部署旧版本可恢复静态产物。GitHub 对应回滚路径为撤销本次 PR 的合并提交。

[GitHub 正式版本及对应提交](https://github.com/Ethan-codeer/aeronaut/releases/tag/v1.4.1)
