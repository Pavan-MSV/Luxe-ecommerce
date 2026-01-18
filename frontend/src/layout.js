import { onAuthStateChanged } from "firebase/auth";
import { auth } from './auth.js';

export function initLayout() {
  const navHTML = `
    <nav>
      <div class="container flex justify-between items-center">
        <a href="/" style="font-size: 1.5rem; font-weight: 700;">
            Luxe<span style="color:var(--primary)">.</span>
        </a>
        <div class="nav-links">
          <a href="/" class="nav-link">Home</a>
          <a href="/shop.html" class="nav-link">Shop</a>
          <a href="/orders.html" class="nav-link" id="nav-orders" style="display: none;">My Orders</a>
          <a href="/profile.html" class="nav-link" id="nav-profile" style="display: none;">Profile</a>
          <a href="/cart.html" class="nav-link">Cart <span id="cart-count" class="cart-badge">0</span></a>
        </div>
        <div class="flex items-center gap-4">
             <span id="user-display" style="font-size: 0.9rem; color: var(--text-muted);"></span>
             <a href="/login.html" id="auth-btn" class="btn btn-primary" style="padding:0.5rem 1.2rem; font-size:0.9rem">Sign In</a>
        </div>
      </div>
    </nav>
  `;
  document.body.insertAdjacentHTML('afterbegin', navHTML);

  // Auth State Listener for UI Name Display
  onAuthStateChanged(auth, (user) => {
    const authBtn = document.getElementById('auth-btn');
    const userDisplay = document.getElementById('user-display');

    if (user) {
      authBtn.innerText = "Log Out";
      authBtn.href = "#";
      authBtn.addEventListener('click', () => auth.signOut());

      if (user.displayName) {
        userDisplay.innerText = `Hi, ${user.displayName}`;
      }
      document.getElementById('nav-orders').style.display = 'block';
      document.getElementById('nav-profile').style.display = 'block';
    } else {
      authBtn.innerText = "Sign In";
      authBtn.href = "/login.html";
      userDisplay.innerText = "";
      document.getElementById('nav-orders').style.display = 'none';
      document.getElementById('nav-profile').style.display = 'none';
    }
  });
}
