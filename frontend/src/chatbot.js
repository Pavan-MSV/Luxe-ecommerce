import { API_URL } from './api.js';

export function initChatbot() {
    if (document.getElementById('chat-widget')) return; // Prevent duplicate
    const chatHTML = `
    <div id="chat-widget" style="position: fixed; bottom: 2rem; right: 2rem; z-index: 999; display: flex; flex-direction: column; align-items: flex-end;">
       <div id="chat-window" class="glass-card" style="display: none; width: 300px; height: 400px; margin-bottom: 1rem; flex-direction: column; padding: 0; overflow: hidden;">
          <div style="background: var(--primary); padding: 1rem; font-weight: bold;">Luxe Assistant</div>
          <div id="chat-messages" style="flex: 1; padding: 1rem; overflow-y: auto; display: flex; flex-direction: column; gap: 0.5rem;">
             <div style="background: rgba(255,255,255,0.1); padding: 0.5rem; border-radius: var(--radius-sm); align-self: flex-start;">Hi! Ask me anything.</div>
          </div>
          <div style="padding: 1rem; border-top: 1px solid rgba(255,255,255,0.1);">
             <input type="text" id="chat-input" placeholder="Type a message..." style="width: 100%; bg: transparent; border: none; outline: none; color: white; background: transparent;">
          </div>
       </div>
       <button id="chat-toggle" class="btn btn-primary" style="border-radius: 50%; width: 60px; height: 60px; font-size: 1.5rem;">💬</button>
    </div>
  `;
    document.body.insertAdjacentHTML('beforeend', chatHTML);

    const toggle = document.getElementById('chat-toggle');
    const window = document.getElementById('chat-window');
    const input = document.getElementById('chat-input');
    const messages = document.getElementById('chat-messages');

    // Prefer configured backend URL; fall back to relative /api for local dev
    const base = (API_URL || '').replace(/\/$/, '');
    const chatEndpoint = base ? `${base}/chat` : '/api/chat';

    toggle.addEventListener('click', () => {
        const isHidden = window.style.display === 'none';
        window.style.display = isHidden ? 'flex' : 'none';
    });

    input.addEventListener('keypress', async (e) => {
        if (e.key === 'Enter' && input.value.trim()) {
            const userMsg = input.value.trim();
            addMessage(userMsg, 'user');
            input.value = '';

            try {
                const res = await fetch(chatEndpoint, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: userMsg })
                });
                const data = await res.json();
                addMessage(data.response, 'bot');
            } catch (err) {
                addMessage("Sorry, I'm having trouble connecting.", 'bot');
            }
        }
    });

    function addMessage(text, sender) {
        const div = document.createElement('div');
        div.innerText = text;
        div.style.padding = '0.5rem 0.8rem';
        div.style.borderRadius = 'var(--radius-sm)';
        div.style.maxWidth = '80%';

        if (sender === 'user') {
            div.style.alignSelf = 'flex-end';
            div.style.background = 'var(--primary)';
        } else {
            div.style.alignSelf = 'flex-start';
            div.style.background = 'rgba(255,255,255,0.1)';
        }

        messages.appendChild(div);
        messages.scrollTop = messages.scrollHeight;
    }
}
