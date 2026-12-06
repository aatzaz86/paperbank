import type { Metadata } from "next";
import "../site.css";
import "./quiz.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { JsonLd } from "@/components/JsonLd";
import { QuizApp } from "@/components/quiz/QuizApp";
import { pageMetadata, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Online Test — Free MCQ Practice Tests for Pakistani Boards",
  description:
    "Take free online MCQ tests for Punjab, Federal and Sindh boards — Class 9 to 12, all subjects. Instant score, correct answers and explanations. Built on the 2027 syllabus.",
  path: "/online-test",
  keywords: ["online test", "MCQ test", "9th class online test", "10th class MCQ test", "physics online test", "free quiz Pakistan boards"],
});

const FAQS = [
  { q: "Are the online tests free?", a: "Yes. You can take free MCQ practice tests for any board, class and subject, with instant scoring and the correct answers shown at the end." },
  { q: "Which boards and classes are covered?", a: "Online tests cover Punjab, Federal and Sindh boards for Class 9 to 12, across all major subjects, built on the official 2027 syllabus." },
  { q: "Can I take a chapter-wise test?", a: "Yes. Choose one or more chapters before starting, or leave chapters empty to be tested on the whole book." },
];

export default function OnlineTestPage() {
  return (
    <div className="site">
      <JsonLd data={faqLd(FAQS)} />
      <SiteHeader />
      <QuizApp />
      <SiteFooter />
    </div>
  );
}
