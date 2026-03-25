const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';


function buildQuery(params) {
  const searchParams = new URLSearchParams();
  Object.entries(params).forEach(([key, value]) => {
    if (value) {
      searchParams.append(key, value);
    }
  });
  return searchParams.toString();
}


async function request(path, options = {}) {
  const {
    method = 'GET',
    params = {},
    body,
  } = options;
  const query = buildQuery(params);
  const url = `${API_BASE_URL}${path}${query ? `?${query}` : ''}`;
  const response = await fetch(url, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await response.text();
  const payload = text ? JSON.parse(text) : null;
  if (!response.ok) {
    throw new Error(payload?.message || `Request failed with status ${response.status}`);
  }
  return payload;
}


export function loginWithPassword(credentials) {
  return request('/api/auth/login/', {
    method: 'POST',
    body: credentials,
  });
}


export function fetchFilters() {
  return request('/api/filters/');
}


export function fetchDashboard(params) {
  return request('/api/dashboard/', {
    params,
  });
}
