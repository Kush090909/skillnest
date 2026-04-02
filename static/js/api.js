const API = 'http://127.0.0.1:8000/api';

function getToken() {
    return localStorage.getItem('access_token');
}

async function apiFetch(endpoint, method = 'GET', body = null) {
    const headers = { 'Content-Type': 'application/json' };
    const token = getToken();
    if (token) headers['Authorization'] = `Bearer ${token}`;

    const options = { method, headers };
    if (body) options.body = JSON.stringify(body);

    const response = await fetch(`${API}${endpoint}`, options);
    return response;
}