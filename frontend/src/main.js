import './style.css'
import { initLayout } from './layout.js'
import { fetchProducts } from './api.js'
import { cart } from './cart.js'
import { initChatbot } from './chatbot.js'

// Initialize Navigation & Chatbot
initLayout();
initChatbot();

// Home Page Logic
async function loadFeatured() {
  const grid = document.getElementById('featured-grid');
  if (!grid) return;

  const products = await fetchProducts();

  if (products.length === 0) {
    grid.innerHTML = '<div class="glass-card" style="grid-column: 1/-1; text-align: center;">Unable to load products. Ensure backend is running.</div>';
    return;
  }

  // Show more items on the hero section
  const featured = products.slice(0, 6);

  grid.innerHTML = featured.map((product, index) => `
    <div class="glass-card product-card animate-fade-in delay-${(index + 1) * 100}">
        <div style="background: #2a2a30; border-radius: var(--radius-sm); overflow: hidden;">
            <img src="${product.image}" alt="${product.name}" class="product-image">
        </div>
        <div class="product-info">
            <div class="flex justify-between items-start">
                <h3 style="font-size: 1.1rem; margin-bottom: 0.2rem;">${product.name}</h3>
                <span class="price">$${product.price}</span>
            </div>
            <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1rem;">${product.description}</p>
            <button class="btn btn-outline add-to-cart-btn" data-id="${product.id}" style="width: 100%; border-color: var(--primary); color: var(--primary);">Add to Cart</button>
        </div>
    </div>
  `).join('');

  // Attach Event Listeners
  document.querySelectorAll('.add-to-cart-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      const id = parseInt(e.target.dataset.id);
      const product = products.find(p => p.id === id);
      if (product) cart.add(product);
    });
  });
}

loadFeatured();
