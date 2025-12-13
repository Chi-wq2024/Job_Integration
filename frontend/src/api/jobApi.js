export async function getJobsByCity(city) {
  const response = await fetch(`https://your-backend.com/jobs?city=${city}`);
  if (!response.ok) throw new Error("Failed to fetch jobs");
  return await response.json();
}
