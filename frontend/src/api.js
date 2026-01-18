// TODO: Update this URL after deploying the backend (e.g., https://your-app.onrender.com)
export const API_URL = 'http://localhost:5000/api';
// export const API_URL = '/api'; // Use this if using Vite proxy locally

export async function fetchProducts() {
    try {
        const response = await fetch(`${API_URL}/products`);
        if (!response.ok) throw new Error('Failed to fetch products');
        return await response.json();
    } catch (error) {
        console.error('Error fetching products:', error);
        return [];
    }
}
