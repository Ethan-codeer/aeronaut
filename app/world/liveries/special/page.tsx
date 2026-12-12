import {
  CollectionHero,
  Gallery,
  Notice,
} from "@/components/liveries/showcase";
export const metadata = { title: "Beyond the Ordinary · 特别涂装馆" };
export default function Special() {
  return (
    <>
      <CollectionHero />
      <div className="container page-content">
        <Gallery />
        <Notice />
      </div>
    </>
  );
}
