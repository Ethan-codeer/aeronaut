import { CollectionHero, Notice } from "@/components/liveries/showcase";
export const metadata = { title: "Flying Honu · 全日空飞行海龟系列" };
export default function Collection() {
  return (
    <>
      <CollectionHero compare />
      <div className="container">
        <Notice />
      </div>
    </>
  );
}
