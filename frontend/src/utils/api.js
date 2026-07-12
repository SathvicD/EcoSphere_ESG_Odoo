const API_BASE = import.meta.env.VITE_API_BASE || "http://127.0.0.1:8000/api";

async function fetchApi(path) {
  const response = await fetch(`${API_BASE}${path}`);
  if (!response.ok) {
    throw new Error(`Failed to fetch ${path}`);
  }
  return response.json();
}

export async function fetchOverview() {
  return fetchApi("/overview");
}

export async function fetchEnvironmental() {
  return fetchApi("/environmental");
}

export async function fetchSocial() {
  return fetchApi("/social");
}

export async function fetchGovernance() {
  return fetchApi("/governance");
}

export async function fetchGamification() {
  return fetchApi("/gamification");
}
