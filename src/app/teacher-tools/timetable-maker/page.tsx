import type { Metadata } from "next";
import Link from "next/link";
import "../../site.css";
import "./timetable.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { TimetableMaker } from "@/components/tools/TimetableMaker";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "School Timetable Maker — Free, English & Urdu",
  description:
    "Free school timetable maker for Pakistani schools. Set your days, periods and times, assign a subject and teacher to each period, and print a class timetable, a whole-school sheet, or a teacher-wise schedule. English, Urdu or both.",
  path: "/teacher-tools/timetable-maker",
  noBrand: true,
  keywords: [
    "school timetable maker", "timetable maker", "class timetable maker", "free timetable maker Pakistan",
    "teacher timetable", "period timetable maker", "Urdu timetable maker", "school time table software",
    "class schedule maker", "time table generator school",
  ],
});

const FAQS = [
  { q: "Is the timetable maker free?", a: "Yes, it is completely free. Set up your days, periods and classes, fill in the subjects and teachers, and print or save as PDF. Your work is saved in your own browser." },
  { q: "Can I make the timetable in Urdu?", a: "Yes. Choose English, Urdu, or Both. The day names, period labels and headings appear in your chosen language, and you can type subjects and teacher names in Urdu or English." },
  { q: "Can I see each teacher's schedule?", a: "Yes. Switch to the Teacher-wise view to print a separate timetable for every teacher, with the total number of periods each one has. If a teacher is placed in two classes at the same time, the clash is highlighted." },
  { q: "Can I set different times for each period?", a: "Yes. You can set the start and end time of every period, mark any period as a break, and add or remove periods as your school needs." },
  { q: "Can I make a timetable for the whole school?", a: "Yes. Add every class, fill in each one, and use the Whole-school view to print all classes together, with the school name and session on top." },
];

export default function TimetableMakerPage() {
  const crumbs = [
    { name: "Home", path: "/" },
    { name: "Teacher Tools", path: "/teacher-tools/timetable-maker" },
    { name: "Timetable Maker", path: "/teacher-tools/timetable-maker" },
  ];
  return (
    <div className="pbsite no-js">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(FAQS)]} />
      <SiteHeader variant="hero" />

      <section className="page-hero no-print">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
        </div>
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb">
            <ol>
              {crumbs.slice(0, 2).map((c, i) => (
                <li key={i}>{i === 0 ? <Link href={c.path}>{c.name}</Link> : <span>{c.name}</span>}</li>
              ))}
            </ol>
          </nav>
          <h1>School Timetable Maker — Free, English &amp; Urdu</h1>
          <p className="lede">
            Build a class timetable in minutes: set your days, periods and times, then type a subject and teacher in each
            box. Print one class, the whole school, or a separate schedule for each teacher. No sign-up.
          </p>
        </div>
      </section>

      <main className="tt-main">
        <TimetableMaker />
      </main>

      <section className="doc no-print">
        <h2>Frequently Asked Questions</h2>
        <div className="faq">
          {FAQS.map((f) => (
            <details key={f.q}>
              <summary>{f.q}</summary>
              <div className="ans">{f.a}</div>
            </details>
          ))}
        </div>
      </section>

      <SiteFooter />
      <SiteScripts />
    </div>
  );
}
