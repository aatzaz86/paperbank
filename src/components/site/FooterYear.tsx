"use client";

import { useEffect, useState } from "react";

// Pages are built ahead of time, so a year worked out on the server stays
// fixed until the next deploy. Show the build year first, then switch to
// the visitor's current year in the browser.
export function FooterYear() {
  const [year, setYear] = useState(() => new Date().getFullYear());
  useEffect(() => {
    setYear(new Date().getFullYear());
  }, []);
  return <span suppressHydrationWarning>{year}</span>;
}
