import Link from "next/link";
import { PageHeading } from "@/components/ui";
import { ThreeExplorer } from "@/components/three-explorer/explorer";
import { hangarAssets } from "@/lib/three-explorer/digital-hangar";
export const metadata = {
  title: "数字机库 · 3D Explorer",
  robots: { index: false, follow: false },
};
export default function ExplorerPrototype() {
  return (
    <div className="container page-content">
      <Link href="/lab" className="back-link">
        ← 返回飞行实验室
      </Link>
      <PageHeading
        eyebrow="3D EXPLORER / 飞机外形探索"
        title="飞行的轮廓，不止一个角度。"
        description={`探索 ${hangarAssets.length} 款客机。可切换模型精度与材质模式，也可直接查看五个角度的渲染图。`}
      />
      <div className="module-links">
        <Link href="/lab/anatomy">认识飞机部件 ↗</Link>
        <Link href="/dictionary/wing">机翼术语 ↗</Link>
        <Link href="/dictionary/turbofan">涡扇发动机术语 ↗</Link>
      </div>
      <ThreeExplorer />
    </div>
  );
}
