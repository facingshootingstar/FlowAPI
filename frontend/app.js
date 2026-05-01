// FlowAPI — Frontend Application
const API_BASE = '/api/v1';

// ═══ Tab Switching ═══
function switchTab(tab) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.nav-tab').forEach(el => el.classList.remove('active'));
    document.getElementById(`tab-${tab}`).classList.add('active');
    document.querySelector(`[data-tab="${tab}"]`).classList.add('active');

    if (tab === 'marketplace') loadAPIs();
    if (tab === 'keys') loadKeys();
    if (tab === 'analytics') loadAnalytics();
    if (tab === 'playground') loadPlaygroundAPIs();
}

// ═══ Marketplace ═══
async function loadAPIs() {
    const res = await fetch(`${API_BASE}/apis/`);
    const apis = await res.json();
    const grid = document.getElementById('api-grid');
    grid.innerHTML = apis.map(api => `
        <div class="api-card">
            <div class="api-card-header">
                <span class="api-card-name">${api.name}</span>
                <span class="method-badge method-${api.method}">${api.method}</span>
            </div>
            <p class="api-card-desc">${api.description}</p>
            <div class="api-card-footer">
                <div class="api-card-meta">
                    <span class="category-badge">${api.category}</span>
                    <span class="rate-limit">${api.rate_limit} req/min</span>
                </div>
                <span class="rate-limit">${api.version}</span>
            </div>
        </div>
    `).join('');
}

// ═══ API Keys ═══
async function loadKeys() {
    const res = await fetch(`${API_BASE}/keys/`);
    const keys = await res.json();
    const list = document.getElementById('keys-list');
    list.innerHTML = keys.map(k => `
        <div class="key-row">
            <div class="key-value" title="${k.key}">${k.key}</div>
            <div class="key-meta">
                <span class="tier-badge tier-${k.tier}">${k.tier}</span>
                <span style="font-size:12px;color:var(--text-muted)">${k.usage_count} uses</span>
                ${k.is_active
                    ? `<button class="btn btn-danger btn-sm" onclick="revokeKey('${k.key}')">Revoke</button>`
                    : '<span style="font-size:12px;color:var(--error)">Revoked</span>'}
            </div>
        </div>
    `).join('');
}

async function createNewKey() {
    const name = prompt('Enter key name:');
    if (!name) return;
    await fetch(`${API_BASE}/keys/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, tier: 'free' }),
    });
    loadKeys();
}

async function revokeKey(key) {
    if (!confirm('Revoke this key?')) return;
    await fetch(`${API_BASE}/keys/${key}`, { method: 'DELETE' });
    loadKeys();
}

// ═══ Analytics ═══
async function loadAnalytics() {
    const [summaryRes, logsRes] = await Promise.all([
        fetch(`${API_BASE}/analytics/summary`),
        fetch(`${API_BASE}/analytics/logs?limit=20`),
    ]);
    const summary = await summaryRes.json();
    const logs = await logsRes.json();

    document.getElementById('stats-grid').innerHTML = `
        <div class="stat-card">
            <div class="stat-value" style="color:var(--accent)">${summary.total_requests}</div>
            <div class="stat-label">Total Requests</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" style="color:var(--success)">${summary.success_rate}%</div>
            <div class="stat-label">Success Rate</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" style="color:var(--info)">${summary.avg_latency_ms}ms</div>
            <div class="stat-label">Avg Latency</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" style="color:var(--accent-secondary)">${summary.total_apis}</div>
            <div class="stat-label">Active APIs</div>
        </div>
    `;

    const table = document.getElementById('logs-table');
    table.innerHTML = `
        <div class="log-row">
            <span>Method</span><span>Path</span><span>Status</span><span>Latency</span><span>Time</span>
        </div>
        ${logs.map(l => `
            <div class="log-row">
                <span class="method-badge method-${l.method}" style="font-size:10px;padding:2px 6px">${l.method}</span>
                <span style="font-family:var(--font-mono);font-size:12px;color:var(--text-secondary)">${l.path}</span>
                <span class="status-${l.status_code}">${l.status_code}</span>
                <span style="color:var(--text-muted)">${l.latency_ms}ms</span>
                <span style="font-size:11px;color:var(--text-muted)">${new Date(l.timestamp * 1000).toLocaleString()}</span>
            </div>
        `).join('')}
    `;
}

// ═══ Playground ═══
async function loadPlaygroundAPIs() {
    const res = await fetch(`${API_BASE}/apis/`);
    const apis = await res.json();
    const select = document.getElementById('playground-api');
    select.innerHTML = apis.map(a => `<option value="${a.id}">${a.name} (${a.method})</option>`).join('');
    updatePlaygroundParams();
}

function updatePlaygroundParams() {
    const apiId = document.getElementById('playground-api').value;
    const params = document.getElementById('playground-params');
    const paramFields = {
        'weather-v1': [{ name: 'city', label: 'City', default: 'Tokyo' }],
        'translate-v1': [
            { name: 'text', label: 'Text', default: 'Hello, how are you?' },
            { name: 'target', label: 'Target Language', default: 'vi' },
        ],
        'sentiment-v1': [{ name: 'text', label: 'Text to analyze', default: 'I love this product!' }],
        'qrcode-v1': [{ name: 'text', label: 'Text/URL', default: 'https://github.com' }],
        'jokes-v1': [],
    };

    const fields = paramFields[apiId] || [];
    params.innerHTML = fields.map(f => `
        <div class="form-group" style="margin-top:12px">
            <label class="form-label">${f.label}</label>
            <input class="form-input playground-param" data-name="${f.name}" value="${f.default}">
        </div>
    `).join('');
}

async function runPlayground() {
    const apiId = document.getElementById('playground-api').value;
    const paramInputs = document.querySelectorAll('.playground-param');
    const parameters = {};
    paramInputs.forEach(inp => { parameters[inp.dataset.name] = inp.value; });

    const statusEl = document.getElementById('playground-status');
    const resultEl = document.getElementById('playground-result');
    statusEl.textContent = '⏳ Loading...';
    statusEl.style.background = 'rgba(59,130,246,0.1)';
    statusEl.style.color = 'var(--info)';

    try {
        const res = await fetch(`${API_BASE}/playground/test`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ api_id: apiId, parameters }),
        });
        const data = await res.json();

        statusEl.textContent = `✅ ${data.status} — ${data.meta.latency_ms}ms`;
        statusEl.style.background = 'rgba(16,185,129,0.1)';
        statusEl.style.color = 'var(--success)';
        resultEl.textContent = JSON.stringify(data, null, 2);
    } catch (e) {
        statusEl.textContent = '❌ Error';
        statusEl.style.background = 'rgba(239,68,68,0.1)';
        statusEl.style.color = 'var(--error)';
        resultEl.textContent = `Error: ${e.message}`;
    }
}

// ═══ Create API Modal ═══
function showCreateModal() { document.getElementById('create-modal').classList.add('visible'); }
function hideCreateModal() { document.getElementById('create-modal').classList.remove('visible'); }

async function submitCreateAPI() {
    const name = document.getElementById('new-api-name').value;
    const description = document.getElementById('new-api-desc').value;
    const method = document.getElementById('new-api-method').value;
    const path = document.getElementById('new-api-path').value;
    const category = document.getElementById('new-api-category').value;
    const rate_limit = parseInt(document.getElementById('new-api-rate').value);

    if (!name || !path) return alert('Name and path are required');

    await fetch(`${API_BASE}/apis/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, description, method, path, category, rate_limit }),
    });

    hideCreateModal();
    loadAPIs();
}

// ═══ Init ═══
document.addEventListener('DOMContentLoaded', () => loadAPIs());
