export default function ScenarioDetail({ params }: { params: { id: string } }) {
  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">Scenario Details ({params.id})</h1>
      <p>Simulation results will be displayed here.</p>
    </div>
  );
}
