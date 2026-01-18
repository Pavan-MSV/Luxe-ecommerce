export class Cart {
    constructor() {
        this.items = JSON.parse(localStorage.getItem('cart')) || [];
        this.updateBadge();
    }

    add(product) {
        const existing = this.items.find(item => item.id === product.id);
        if (existing) {
            existing.quantity += 1;
        } else {
            this.items.push({ ...product, quantity: 1 });
        }
        this.save();
        this.showToast(`Added ${product.name} to cart`);

    }

    save() {
        localStorage.setItem('cart', JSON.stringify(this.items));
        this.updateBadge();
    }

    updateBadge() {
        const count = this.items.reduce((sum, item) => sum + item.quantity, 0);
        const badge = document.getElementById('cart-count');
        if (badge) badge.innerText = count;
    }

    showToast(message) {
        const toast = document.createElement('div');
        toast.className = 'glass-card animate-fade-in';
        toast.style.position = 'fixed';
        toast.style.bottom = '2rem';
        toast.style.right = '2rem';
        toast.style.padding = '1rem 2rem';
        toast.style.zIndex = '1000';
        toast.style.background = 'rgba(20, 184, 166, 0.9)'; // Teal accent
        toast.innerText = message;

        document.body.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    }
}

export const cart = new Cart();
