import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000" });
export const startScan = (ip) => api.post("/scan", { ip });
