const API_URL = "http://127.0.0.1:8000";

export async function analyzeMission(data: {
  mission_name: string;
  destination: string;
  duration: number;
}) {
  const response = await fetch(`${API_URL}/analyze`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    throw new Error("Failed to analyze mission");
  }

  return response.json();
}