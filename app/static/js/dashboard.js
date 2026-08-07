/**
 * Dashboard — fetches stats from /api/stats and renders Chart.js charts.
 */

document.addEventListener('DOMContentLoaded', async () => {
    try {
        const res = await fetch('/api/stats');
        const data = await res.json();

        // Update stat cards
        const avgEl = document.getElementById('stat-avg-score');
        if (avgEl) avgEl.textContent = data.avg_match_score || '—';

        // ── Match Score Bar Chart ──────────────────────────────────
        const scoreCtx = document.getElementById('scoreChart');
        if (scoreCtx && data.titles.length) {
            new Chart(scoreCtx.getContext('2d'), {
                type: 'bar',
                data: {
                    labels: data.titles,
                    datasets: [{
                        label: 'Match Score',
                        data: data.scores,
                        backgroundColor: 'rgba(99, 102, 241, 0.6)',
                        borderColor: '#6366f1',
                        borderWidth: 1,
                        borderRadius: 6,
                    }],
                },
                options: {
                    responsive: true,
                    scales: {
                        y: { beginAtZero: true, max: 100, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.04)' } },
                        x: { ticks: { color: '#94a3b8' }, grid: { display: false } },
                    },
                    plugins: { legend: { labels: { color: '#f1f5f9' } } },
                },
            });
        }

        // ── Doughnut Chart ────────────────────────────────────────
        const recCtx = document.getElementById('recChart');
        if (recCtx) {
            new Chart(recCtx.getContext('2d'), {
                type: 'doughnut',
                data: {
                    labels: ['Recommendations', 'Chat Messages'],
                    datasets: [{
                        data: [data.total_recommendations, data.chat_messages],
                        backgroundColor: ['#6366f1', '#8b5cf6'],
                        borderWidth: 0,
                    }],
                },
                options: {
                    responsive: true,
                    plugins: { legend: { labels: { color: '#f1f5f9' } } },
                },
            });
        }
    } catch (err) {
        console.warn('Dashboard stats unavailable:', err);
    }

    // ── Chat functionality ─────────────────────────────────────────
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');
    const chatMessages = document.getElementById('chatMessages');

    function addBubble(text, role) {
        const div = document.createElement('div');
        div.className = `chat-bubble ${role}`;
        div.textContent = text;
        chatMessages.appendChild(div);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    async function sendMessage() {
        const msg = chatInput.value.trim();
        if (!msg) return;
        addBubble(msg, 'user');
        chatInput.value = '';
        sendBtn.disabled = true;

        try {
            const res = await fetch('/career/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: msg }),
            });
            const data = await res.json();
            addBubble(data.reply || data.error, 'assistant');
        } catch {
            addBubble('Network error — please try again.', 'assistant');
        } finally {
            sendBtn.disabled = false;
            chatInput.focus();
        }
    }

    if (sendBtn) sendBtn.addEventListener('click', sendMessage);
    if (chatInput) chatInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') sendMessage();
    });
});
