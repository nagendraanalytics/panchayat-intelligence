export default function GPPage({ params }: { params: { code: string } }) {
  return (
    <main style={{ padding: 40 }}>
      <h1>GP: {params.code}</h1>
      <p>Assessment dashboard coming soon.</p>
    </main>
  );
}