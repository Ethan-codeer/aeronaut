# AERONAUT 1.4.2 · Beyond the Ordinary

2026-12-12 · Special Livery Collection · 部分交付

[特别涂装馆](https://aeronaut-v1.ycwang1110.chatgpt.site/world/liveries/special) · [Flying Honu 对照](https://aeronaut-v1.ycwang1110.chatgpt.site/world/liveries/collections/ana-flying-honu) · [博物馆](https://aeronaut-v1.ycwang1110.chatgpt.site/world/liveries)

公开范围包括六份中英文档案、11 张有独立许可的实机照片，以及两个已有三维藏品的六视角查看器。六套目标彩绘均已进行内部 UV 和 Blender 试绘，**新增可公开切换的真实特别涂装为 0 套**。原有 12 款飞机、24 个正式 GLB、23 套航司纹理与独立性能测试资源保留。本站没有 Vercel 项目，沿用原 ChatGPT Sites 站点，未改访问范围。

## 飞机与彩绘

| 档案与资料 | 时期与状态 | 构型与独立审查发现 | 内部 2K / 4K 字节 |
| --- | --- | --- | ---: |
| [JA381A · Lani](HONU.md) | 2019 年投入航线 | A380-841，Trent 970。睁眼，蓝色，幼龟背甲偏大 | 110376 / 285012 |
| [JA382A · Kai](HONU.md) | 2019 年投入航线 | A380-841，Trent 970。闭眼微笑，海绿色，前鳍描边偏重 | 110422 / 285160 |
| [JA383A · Lā](HONU.md) | 2023 年投入航线 | A380-841，Trent 970。橙色，三根睫毛，甲片偏深。ANA 英文写 LA，保留 ka-la 路径，右侧实拍为 F-WWAL 试飞阶段 | 110798 / 292836 |
| [JA873A · R2-D2 ANA Jet](JET.md) | 2015 至 2025 年，已恢复标准涂装 | 787-9，Trent 1000。仅校准蓝白面板，尾标、联名字样、右侧圆形细节不全 | 23180 / 13204 |
| [A6-EEU · Dubai Expo 2020](INTERNATIONAL.md) | 2021 至 2022 年，历史全机蓝色版 | A380-861，GP7270。左右文案不同，四个发动机文字分区，仅右侧有可用授权照片。人物和标牌仍需重绘 | 124372 / 279114 |
| [ZK-NZE · All Black](INTERNATIONAL.md) | 2014 年交付，2026-10-20 照片仍可见 | 787-9，Trent 1000。银蕨叶片间距、尾翼卷蕨有偏差 | 39960 / 57860 |

ANA 的系列机名和运营时间见 [ANA 夏威夷专题](https://www.ana.co.jp/en/jp/international/area/hawaii/a380/)。观察日期仅证明当日状态。每张图片的原作、作者、许可和变更说明见上述资料及 [Honu](../../data/special/honu.json)、[ANA Jet](../../data/special/jet.json)、[国际档案](../../data/special/international.json)。原图按各自 CC BY、CC BY-SA 或 CC0 条件等比转为 WebP。摄影授权不覆盖独立重制和分发的机身图案、角色、标识或商标。六套图案均为 pending-review，非 CC0，未获官方认可。内部试绘由独立本地版本库保存，未上传公共 GitHub、网站或 Release 附件。云端工作区存续期以外的私有备份尚未落实。

## 设计与兼容性

- 同一 A380-800 v1 和 787-9 v1 的 UV 与材质语义保持不变。A380-800 为 Trent 900 系列母版，787-9 为 GEnx-1B。后三架需要相应的发动机构型才能准确展示。Expo 的外侧短舱在审查时临时下移 380/1024 个 UV 高度，未写入母版和 GLB。飞机跨版本换色仍通过现有运行时按需挂载一张 sRGB Base Color。
- A380 Balanced / Ultra 分别为 174072 / 394384 三角面，1728848 / 3869844 字节。787-9 分别为 98200 / 235032 三角面，1053592 / 2403932 字节。无 Lite、无按航司复制的模型。
- [资产尺寸与 SHA-256](VALIDATION.json) 区分 public 和 privateStudies。2K 为 2048 × 1024，4K 为 4096 × 2048，单图 RGBA 含 mipmaps 约 10.67 / 42.67 MiB。切换期间旧纹理与新纹理会暂时共存。WebP 体积不等于显存。
- 独立 QA 检查了 36 张 Cycles 试绘、三机同场图和 11 张实机照片。未见明显左右反字或大面积接缝断裂。海龟机腹、翼尖和幼龟仍需精调。公开对照采用署名摄影，左侧同一系列，右侧视角及年代不同。无虚假三维入口。
- 可公开的 Blender 图组来自已有 [D-ABYT](https://aeronaut-v1.ycwang1110.chatgpt.site/world/liveries/3d-747-8i-lufthansa-retro) 和 [D-ANRA](https://aeronaut-v1.ycwang1110.chatgpt.site/world/liveries/3d-a330-900-condor)。每架含左右侧、左右前方、垂尾及机身细节。Condor 为品牌条纹系列。D-ABYT 的周年纪念与复古主题可同时筛选。没有把它们计入六套新增目标。

## 质量与回滚

Node 22 下运行 npm run lint、npm run typecheck、npm test、npm run build 和本地静态服务器的 npm run test:routes。25 组 130 项通过，310 个静态生成项，308 条应用路由、453 个链接目标、6 个预期 404。数字机库脚本核查 12 个母版、24 个 GLB、60 张原有渲染图、两级 UV 与 23 套既有纹理。新增测试覆盖注册号、归属、解码、别名、集合、筛选、审核隔离、URL、竞态及资源释放。

Linux Chromium 和桌面 WebKit 触控模拟均验证了窄屏、系列左右切换、藏品筛选、摄影详情、六视角和三维跳转。图库浏览未请求 GLB 或 2K/4K 贴图。D-ABYT 换白模再选回及切换 Ultra，每档仅请求一次几何文件。

[内部切换测试](SWITCH-TEST.json) 使用本地拦截的真实试绘字节、原 Three.js 运行时、640 × 400 Chromium SwiftShader。A380 两档各 34 次绘制调用。Balanced 顺序 21 次，Ultra 3 次，另各有三次并发请求与一次错误哈希。纹理计数从 1 到 2，连续切换维持 2，恢复白模回到 1。切换耗时中位数为 89.3 / 1103.5 ms，受云端软件渲染和并发负载影响。无真实设备帧率数据。

**Device verification pending.** 在 iPad Safari 打开 [D-ABYT](https://aeronaut-v1.ycwang1110.chatgpt.site/lab/3d-explorer?aircraft=747-8i&livery=lufthansa-retro&quality=balanced)，反复切换白模与航司、双指缩放平移、切换 Ultra 后退出。用 Web Inspector 记录帧时间、资源数与上下文恢复。未公开的海龟纹理不在此设备检查范围。

上一个原站版本为 Sites 14，提交 2e3e070946ba87eb9ffcd9b2d39e9bdccdbb97a3。GitHub 上一次稳定 main 为 110ba1ec3b6c01ef54d1404023afebbbbdd487b1，保留 v1.4.1。回滚网站时重新部署 Sites 14。代码回滚可从 main 开分支对本次合并执行 git revert -m 1，注意这也会撤回此前仅在 Sites 的扩编。如需保留 12 架模型，以 2e3e070 为回滚树并验证。不会重写 main 历史。

专题功能提交 b4c8b8d667c6097e73e9c93f5e42bd46eaa2149b。最终源码、部署核验与发布状态见本版本发布记录。

## 正式站点核验 · 2026-12-12

- [变更 #3](https://github.com/Ethan-codeer/aeronaut/pull/3) 的 [GitHub Actions](https://github.com/Ethan-codeer/aeronaut/actions/runs/48961447241) 已通过。合并提交为 [632ea1a83f99f10515104158bd5113e4149fb448](https://github.com/Ethan-codeer/aeronaut/commit/632ea1a83f99f10515104158bd5113e4149fb448)。
- [原网站](https://aeronaut-v1.ycwang1110.chatgpt.site) 已部署 Sites 第 15 版。构建源 405c4be202c959596d35c9307d0bd44aa0f43370 与合并提交的 Git 树一致。打包文件 55,210,918 字节，托管服务已接收。最大 Git 跟踪文件 5,616,986 字节。已核实 15 个公网页面，按 SHA-256 核实 156 个线上文件，包括全部 24 个 GLB、46 张已发布纹理、69 张原有预览及审查图、11 张实机照片、6 张新增 Blender 图。未发现内部试绘文件混入静态导出。
- [GitHub Release · AERONAUT — Special Livery Collection](https://github.com/Ethan-codeer/aeronaut/releases/tag/v1.4.2) 已标为预发布。标签 v1.4.2 指向上述合并提交。已核实 GitHub Latest 仍为 v1.4.1。后续文档提交只补充此核验结果。
