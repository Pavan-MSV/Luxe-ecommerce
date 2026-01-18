import './style.css'
import { initLayout } from './layout.js'
import { fetchProducts } from './api.js'
import { cart } from './cart.js'
import { initChatbot } from './chatbot.js'

initLayout();
initChatbot();

async function loadShop() {
    const grid = document.getElementById('shop-grid');
    if (!grid) return;

    const products = await fetchProducts();

    if (products.length === 0) {
        grid.innerHTML = '<div class="glass-card" style="grid-column: 1/-1; text-align: center;">Unable to load products. Ensure backend is running.</div>';
        return;
    }

    // Categories
    const categories = [...new Set(products.map(p => p.category || 'Other'))];
    // Inject Category Filter
    const filterHTML = `
    <div class="flex gap-4 animate-fade-in" style="margin-bottom: 2rem; overflow-x: auto; padding-bottom: 0.5rem;">
        <button class="btn btn-outline active category-btn" data-category="All" style="border-radius: 99px; padding: 0.5rem 1.2rem;">All</button>
        ${categories.map(cat => `<button class="btn btn-outline category-btn" data-category="${cat}" style="border-radius: 99px; padding: 0.5rem 1.2rem;">${cat}</button>`).join('')}
    </div>
  `;
    grid.parentElement.insertBefore(document.createRange().createContextualFragment(filterHTML), grid);

    // Inject Modal
    const modalHTML = `
    <div id="product-modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); z-index: 1000; justify-content: center; align-items: center; padding: 1rem;">
        <div class="glass-card animate-fade-in" style="width: 100%; max-width: 800px; display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; position: relative; max-height: 90vh; overflow-y: auto;">
            <button id="close-modal" style="position: absolute; top: 1rem; right: 1rem; background: none; border: none; color: white; font-size: 1.5rem; cursor: pointer;">&times;</button>
            <div style="background: #2a2a30; border-radius: var(--radius-sm); display: flex; align-items: center; justify-content: center;">
                <img id="modal-image" src="" alt="Product" style="max-width: 100%; max-height: 400px; object-fit: contain;">
            </div>
            <div class="flex flex-col justify-center">
                <div id="modal-category" style="color: var(--accent); margin-bottom: 0.5rem; font-size: 0.9rem;"></div>
                <h2 id="modal-name" style="margin-bottom: 0.5rem; font-size: 2rem;"></h2>
                <div id="modal-price" style="font-size: 1.5rem; color: var(--primary); margin-bottom: 1.5rem;"></div>
                <p id="modal-description" style="color: var(--text-muted); margin-bottom: 2rem; line-height: 1.6;"></p>
                <button id="modal-add-to-cart" class="btn btn-primary" style="width: 100%; padding: 1rem;">Add to Cart</button>
            </div>
        </div>
    </div>
    `;
    if (!document.getElementById('product-modal')) {
        document.body.insertAdjacentHTML('beforeend', modalHTML);
    }

    const modal = document.getElementById('product-modal');
    const closeModalBtn = document.getElementById('close-modal');
    const modalAddToCartBtn = document.getElementById('modal-add-to-cart');

    function openModal(product) {
        document.getElementById('modal-image').src = product.image;
        document.getElementById('modal-category').innerText = product.category;
        document.getElementById('modal-name').innerText = product.name;
        document.getElementById('modal-price').innerText = `$${product.price}`;
        document.getElementById('modal-description').innerText = product.description;
        modalAddToCartBtn.onclick = () => {
            cart.add(product);
            closeModal();
        };
        modal.style.display = 'flex';
    }

    function closeModal() {
        modal.style.display = 'none';
    }

    closeModalBtn.onclick = closeModal;
    modal.onclick = (e) => {
        if (e.target === modal) closeModal();
    };

    function render(filter = 'All') {
        const filtered = filter === 'All' ? products : products.filter(p => p.category === filter);

        grid.innerHTML = filtered.map((product, index) => `
        <div class="glass-card product-card animate-fade-in" data-id="${product.id}" style="cursor: pointer;">
            <div style="background: #2a2a30; border-radius: var(--radius-sm); overflow: hidden;">
                <img src="${product.image}" alt="${product.name}" class="product-image">
            </div>
            <div class="product-info">
                <div class="flex justify-between items-start">
                    <h3 style="font-size: 1.1rem; margin-bottom: 0.2rem;">${product.name}</h3>
                    <span class="price">$${product.price}</span>
                </div>
                <div style="font-size: 0.8rem; color: var(--accent); margin-bottom: 0.5rem;">${product.category || 'General'}</div>
                <p style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1rem;">${product.description}</p>
                <button class="btn btn-outline add-to-cart-btn" data-id="${product.id}" style="width: 100%; border-color: var(--primary); color: var(--primary);">Add to Cart</button>
            </div>
        </div>
      `).join('');

        // Attach Event Listeners
        document.querySelectorAll('.product-card').forEach(card => {
            card.addEventListener('click', (e) => {
                const id = parseInt(card.dataset.id);
                const product = products.find(p => p.id === id);
                if (product) openModal(product);
            });
        });

        document.querySelectorAll('.add-to-cart-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation(); // Prevent modal from opening
                const id = parseInt(e.target.dataset.id);
                const product = products.find(p => p.id === id);
                if (product) cart.add(product);
            });
        });
    }

    render();

    // Filter Logic
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.category-btn').forEach(b => {
                b.classList.remove('active');
                b.style.borderColor = 'rgba(255,255,255,0.2)';
                b.style.color = 'white';
            });
            e.target.classList.add('active');
            e.target.style.borderColor = 'var(--primary)';
            e.target.style.color = 'var(--primary)';
            render(e.target.dataset.category);
        });
    });
}

loadShop();
