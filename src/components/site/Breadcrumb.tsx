import Link from "next/link";
import { Fragment } from "react";

export function Breadcrumb({ items }: { items: { name: string; path: string }[] }) {
  return (
    <nav className="breadcrumb" aria-label="Breadcrumb">
      {items.map((it, i) => (
        <Fragment key={it.path}>
          {i > 0 && <span className="sep">›</span>}
          {i < items.length - 1 ? <Link href={it.path}>{it.name}</Link> : <span>{it.name}</span>}
        </Fragment>
      ))}
    </nav>
  );
}
