import type { Metadata } from "next";
import "../site.css";
import { ComingSoonBoardPage } from "@/components/site/ComingSoonBoard";
import { comingSoonBoard } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

const BOARD = comingSoonBoard("balochistan-board")!;

export const metadata: Metadata = pageMetadata({
  title: `${BOARD.name} Past Papers & Model Papers 2027 (Coming Soon)`,
  description: `${BOARD.name} board-pattern papers, model papers and online tests are coming soon to PaperBank, for ${BOARD.covers}. Punjab, Federal and Sindh boards are live today.`,
  path: BOARD.path,
  keywords: ["Balochistan board past papers", "BISE Quetta model paper", "BBISE 9th class paper", "Quetta board guess paper 2027"],
});

export default function Page() {
  return <ComingSoonBoardPage board={BOARD} />;
}
