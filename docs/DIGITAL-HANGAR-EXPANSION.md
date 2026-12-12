# 数字机库扩编与涂装更新

数字机库已覆盖机型百科的全部 12 款机型。3D Explorer 与百科查看器提供白模和 23 套经核实的航司涂装。本轮新增 14 套，覆盖 11 款机型。概念配色已退出 3D 查看器，早期概念渲染图保留在涂装博物馆。七个旧版概念 GLB 转入 `assets/legacy-atlas/` 离线档案。

## 新增 Blender 机型

四款几何依据 Airbus、Boeing 机场规划图及发动机资料制作。各机型的元数据列出实际采用的图纸、尺寸基准、构型和简化范围。导出预算以轮廓与网格效率为准。

- **Airbus A321XLR**。 LEAP-1A、ACF 舱门与双侧翼上应急出口、加强型起落架、上翘 Sharklet。 [展示图](../public/models/digital-hangar/a321xlr/front-quarter.webp) · [侧视图](../public/models/digital-hangar/a321xlr/side.webp) · [Blender 母版](../assets/digital-hangar/a321xlr.blend)
- **Airbus A330-900**。 Trent 7000、扫掠上翘翼尖、独立风挡与机头黑色饰区。 [展示图](../public/models/digital-hangar/a330-900/front-quarter.webp) · [侧视图](../public/models/digital-hangar/a330-900/side.webp) · [Blender 母版](../assets/digital-hangar/a330-900.blend)
- **Boeing 767-300ER**。 CF6-80C2、原翼尖、双轴主起落架。历史参考配置以加装小翼之前为准。 [展示图](../public/models/digital-hangar/767-300er/front-quarter.webp) · [侧视图](../public/models/digital-hangar/767-300er/side.webp) · [Blender 母版](../assets/digital-hangar/767-300er.blend)
- **Boeing 777-300ER**。 GE90-115B、后掠翼尖、三轴主起落架。 [展示图](../public/models/digital-hangar/777-300er/front-quarter.webp) · [侧视图](../public/models/digital-hangar/777-300er/side.webp) · [Blender 母版](../assets/digital-hangar/777-300er.blend)

| 机型 | Balanced 三角面 / 字节 | Ultra 三角面 / 字节 | 元数据 |
| --- | ---: | ---: | --- |
| Airbus A321XLR | 80,156 / 858,960 | 190,268 / 1,941,620 | [资料与尺寸](../public/models/digital-hangar/a321xlr/metadata.json) |
| Airbus A330-900 | 114,608 / 1,159,436 | 269,026 / 2,601,372 | [资料与尺寸](../public/models/digital-hangar/a330-900/metadata.json) |
| Boeing 767-300ER | 111,300 / 1,123,536 | 248,620 / 2,347,124 | [资料与尺寸](../public/models/digital-hangar/767-300er/metadata.json) |
| Boeing 777-300ER | 128,484 / 1,288,272 | 285,224 / 2,691,008 | [资料与尺寸](../public/models/digital-hangar/777-300er/metadata.json) |

## 新增航司涂装

每套涂装包括独立 SVG、两档 sRGB Base Color 和三张实际 Blender 渲染图。机型的两档模型共用 UV，涂装切换复用当前 GLB 和视角。Museum 与 Explorer 可以双向打开对应涂装。复古纪念机与机队标准涂装共用同一航司归属，各自有独立预览和分享链接。

| 机型 | 涂装 | 2048×1024 字节 | 4096×2048 字节 | 图稿与证据 |
| --- | --- | ---: | ---: | --- |
| 737-max-8 | 加拿大航空 | 25,662 | 58,880 | [Blender 预览](../public/liveries/737-max-8/air-canada/preview.webp) · [来源与权利说明](../public/liveries/737-max-8/air-canada/manifest.json) |
| 747-8i | 汉莎航空 60 周年复古 | 29,768 | 65,182 | [Blender 预览](../public/liveries/747-8i/lufthansa-retro/preview.webp) · [来源与权利说明](../public/liveries/747-8i/lufthansa-retro/manifest.json) |
| 767-300er | 达美航空 | 26,218 | 59,282 | [Blender 预览](../public/liveries/767-300er/delta/preview.webp) · [来源与权利说明](../public/liveries/767-300er/delta/manifest.json) |
| 777-300er | 加拿大航空 | 31,504 | 73,028 | [Blender 预览](../public/liveries/777-300er/air-canada/preview.webp) · [来源与权利说明](../public/liveries/777-300er/air-canada/manifest.json) |
| 777-300er | 荷兰皇家航空 | 29,350 | 68,426 | [Blender 预览](../public/liveries/777-300er/klm/preview.webp) · [来源与权利说明](../public/liveries/777-300er/klm/manifest.json) |
| 787-9 | 荷兰皇家航空 | 34,364 | 79,898 | [Blender 预览](../public/liveries/787-9/klm/preview.webp) · [来源与权利说明](../public/liveries/787-9/klm/manifest.json) |
| a320neo | 北欧航空 | 28,124 | 64,720 | [Blender 预览](../public/liveries/a320neo/sas/preview.webp) · [来源与权利说明](../public/liveries/a320neo/sas/manifest.json) |
| a320neo | 亚洲航空 | 68,530 | 151,962 | [Blender 预览](../public/liveries/a320neo/airasia/preview.webp) · [来源与权利说明](../public/liveries/a320neo/airasia/manifest.json) |
| a321xlr | 伊比利亚航空 | 31,648 | 69,826 | [Blender 预览](../public/liveries/a321xlr/iberia/preview.webp) · [来源与权利说明](../public/liveries/a321xlr/iberia/manifest.json) |
| a330-900 | 达美航空 | 32,028 | 70,076 | [Blender 预览](../public/liveries/a330-900/delta/preview.webp) · [来源与权利说明](../public/liveries/a330-900/delta/manifest.json) |
| a330-900 | 神鹰航空 · Island | 27,748 | 61,392 | [Blender 预览](../public/liveries/a330-900/condor/preview.webp) · [来源与权利说明](../public/liveries/a330-900/condor/manifest.json) |
| a350-900 | 达美航空 | 29,934 | 66,660 | [Blender 预览](../public/liveries/a350-900/delta/preview.webp) · [来源与权利说明](../public/liveries/a350-900/delta/manifest.json) |
| a380-800 | 韩亚航空 | 35,418 | 76,666 | [Blender 预览](../public/liveries/a380-800/asiana-airlines/preview.webp) · [来源与权利说明](../public/liveries/a380-800/asiana-airlines/manifest.json) |
| e195-e2 | 赫尔维蒂航空 | 20,870 | 46,312 | [Blender 预览](../public/liveries/e195-e2/helvetic-airways/preview.webp) · [来源与权利说明](../public/liveries/e195-e2/helvetic-airways/manifest.json) |

按 RGBA 和完整 mipmap 链估算，单张 Balanced 纹理约 10.67 MiB，Ultra 约 42.67 MiB。WebP 文件体积为传输大小。参考照片用于核对机型和外观，源 SVG 及清单保留权利依据和商标说明。

**C919** 继续使用中性白模。中国东方航空的燕徽已有中国商标评审裁定记录确认著作权，国航凤凰与南航木棉的单独纹理分发许可也尚未核实。 [C919 候选资料](../assets/liveries/c919/candidates.json)

## 复现与验证

使用 Blender 4.3.2、Node.js 22 和锁定依赖。构建单机型、生成独立着色资源并更新网站目录的步骤如下。

```sh
npm ci
bash scripts/digital-hangar/build-aircraft.sh a330-900
node scripts/digital-hangar/index.mjs
node scripts/digital-hangar/livery/pack.mjs prepare a330-900
AERONAUT_CYCLES_SAMPLES=12 blender -b -t 2 --python-exit-code 1 \
  --python scripts/digital-hangar/livery/render_review.py -- a330-900 \
  --master assets/digital-hangar/a330-900.blend --mode livery \
  --output public/liveries/a330-900/condor \
  --texture public/liveries/a330-900/condor/basecolor-4k.webp
node scripts/digital-hangar/livery/pack.mjs catalog
node scripts/digital-hangar/verify.mjs --blender blender
node scripts/digital-hangar/livery/verify.mjs
npm run lint
npm run typecheck
npm run test
npm run build
```

- Blender 重新打开了全部 12 份母版。24 个 GLB 通过格式、尺寸和两档 UV 一致性检查，60 张白模渲染图通过解码与尺寸检查。23 套航司涂装通过纹理校验，并在静态服务上核对了 138 个文件与清单。
- ESLint、TypeScript、118 项 Vitest 测试与 Next.js 静态构建通过。静态预览验证了 301 个应用路由、438 个链接页面和资源，以及 6 个预期返回 404 的路由。
- Chromium 与 Linux WebKit 在触控模拟视口中通过 777-300ER 的博物馆深链、航司切换、Ultra 切换、白模恢复和退出检查。每个浏览器只请求一次 Balanced GLB 和一次 Ultra GLB。真实 iPad 设备验收待完成。

本记录对应扩编开发分支。上一正式版本可从 `v1.4.1` 标签恢复。
