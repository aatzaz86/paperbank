"use client";

import { useSyncExternalStore } from "react";

// Pages are built ahead of time, so a year worked out on the server stays
// fixed until the next deploy. The built HTML carries the build year (`built`,
// passed in by the footer); in the browser React swaps in the visitor's current year.
const noSubscribe = () => () => {};
const thisYear = () => new Date().getFullYear();

export function FooterYear({ built }: { built: number }) {
  const year = useSyncExternalStore(noSubscribe, thisYear, () => built);
  return <span>{year}</span>;
}
