const BASE = "http://localhost:8000";

export async function uploadDocument(file, version = "v1") {
  const form = new FormData();
  form.append("file", file);
  
  const res = await fetch(`${BASE}/api/${version}/upload`, {
    method: "POST",
    body: form,
  });
  
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Upload failed");
  }
  
  return res.json();
}

export async function queryDocument(sessionId, question) {
  const res = await fetch(`${BASE}/api/v1/query`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId, question }),
  });
  
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Query failed");
  }
  
  return res.json();
}