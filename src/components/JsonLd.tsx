// Renders a <script type="application/ld+json"> block. Structured data is how search engines
// and AI answer engines understand the site as entities (Organization, Course, FAQ, Breadcrumbs).

export function JsonLd({ data }: { data: object | object[] }) {
  const json = JSON.stringify(data);
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />;
}
