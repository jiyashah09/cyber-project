export default function ResultsTable({ result }) {
  const rows = [["IP", result.ip], ["ISP", result.isp], ["Country", result.country], ["Open Ports", result.open_ports.join(", ") || "None"], ["Device Guess", result.device_guess], ["Risk Score", `${result.risk_score} (${result.severity})`]];
  return <><table><tbody>{rows.map(([label, value]) => <tr key={label}><td>{label}</td><td>{value}</td></tr>)}</tbody></table>
    {result.report_files?.pdf && <p className="reports">Reports: <a href={`http://localhost:8000${result.report_files.json}`} target="_blank" rel="noreferrer">JSON</a><a href={`http://localhost:8000${result.report_files.pdf}`} target="_blank" rel="noreferrer">PDF</a></p>}
    {result.errors?.length > 0 && <p className="error">Notes: {result.errors.join("; ")}</p>}</>;
}
