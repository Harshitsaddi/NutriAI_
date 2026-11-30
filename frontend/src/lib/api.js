// Shared helpers for talking to the NutriAI backend.

export const API_BASE =
  process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

const TOKEN_KEY = "nutriai_token";
const USER_KEY = "nutriai_user";

export function saveSession(data) {
  sessionStorage.setItem(TOKEN_KEY, data.access_token);
  sessionStorage.setItem(USER_KEY, JSON.stringify(data.user));
}

export function clearSession() {
  sessionStorage.removeItem(TOKEN_KEY);
  sessionStorage.removeItem(USER_KEY);
}

export function getSavedUser() {
  try {
    return JSON.parse(sessionStorage.getItem(USER_KEY) || "null");
  } catch {
    return null;
  }
}

// Sends a request to the API path (e.g. "/food-logs/"), attaching the login token.
// If the session has expired, clears it and sends the user back to login.
export async function apiFetch(path, options = {}) {
  const headers = new Headers(options.headers || {});
  if (options.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const token = sessionStorage.getItem(TOKEN_KEY);
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  const response = await fetch(`${API_BASE}${path}`, { ...options, headers });

  if (response.status === 401 && token && !path.startsWith("/auth/")) {
    clearSession();
    // Plain helper outside React, so a full page navigation is intended here.
    // eslint-disable-next-line @next/next/no-location-assign-relative-destination
    window.location.href = "/login";
  }

  return response;
}

// Today's date as YYYY-MM-DD in the user's own timezone.
export function localDate(date = new Date()) {
  const offset = date.getTimezoneOffset() * 60000;
  return new Date(date.getTime() - offset).toISOString().slice(0, 10);
}

// Query string for the last N days, ending today.
export function recentRangeQuery(days) {
  const start = new Date(Date.now() - days * 24 * 60 * 60 * 1000);
  return `start_date=${localDate(start)}&end_date=${localDate()}`;
}
