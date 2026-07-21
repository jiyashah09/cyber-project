import { useState } from "react";

const publicIpv4 = /^(?:(?:1?\d?\d|2[0-4]\d|25[0-5])\.){3}(?:1?\d?\d|2[0-4]\d|25[0-5])$/;

export default function InputForm({ onScan, loading }) {
  const [ip, setIp] = useState("");
  const [validation, setValidation] = useState("");
  function submit(event) {
    event.preventDefault();
    if (!publicIpv4.test(ip.trim())) { setValidation("Enter a valid IPv4 address."); return; }
    setValidation(""); onScan(ip.trim());
  }
  return <><form onSubmit={submit}><input aria-label="Public IP address" value={ip} onChange={(e) => setIp(e.target.value)} placeholder="8.8.8.8" disabled={loading} />
    <button type="submit" disabled={loading}>{loading ? "Scanning..." : "Start Scan"}</button></form>{validation && <p className="error">{validation}</p>}</>;
}
