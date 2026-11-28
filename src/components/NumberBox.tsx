"use client";
// A number box that can be typed in freely (the box may be empty while typing),
// with − and + buttons for phones. The value is kept within min..max.
import { useState } from "react";

interface Props {
  id?: string;
  value: number;
  min: number;
  max: number;
  onChange: (n: number) => void;
  label: string; // for screen readers when there is no visible label
}

export function NumberBox({ id, value, min, max, onChange, label }: Props) {
  const [text, setText] = useState<string | null>(null); // null = show value
  const clamp = (n: number) => Math.max(min, Math.min(max, Math.round(n)));
  const commit = () => {
    if (text !== null) {
      const n = Number(text);
      if (text.trim() !== "" && Number.isFinite(n)) onChange(clamp(n));
    }
    setText(null);
  };
  return (
    <span className="numbox">
      <button type="button" aria-label={`Less: ${label}`} disabled={value <= min} onClick={() => onChange(clamp(value - 1))}>−</button>
      <input
        id={id}
        type="text"
        inputMode="numeric"
        aria-label={label}
        value={text ?? String(value)}
        onChange={(e) => {
          const t = e.target.value.replace(/[^0-9]/g, "");
          setText(t);
          const n = Number(t);
          if (t !== "" && n >= min && n <= max) onChange(n);
        }}
        onBlur={commit}
        onKeyDown={(e) => { if (e.key === "Enter") { e.preventDefault(); commit(); } }}
      />
      <button type="button" aria-label={`More: ${label}`} disabled={value >= max} onClick={() => onChange(clamp(value + 1))}>+</button>
    </span>
  );
}
