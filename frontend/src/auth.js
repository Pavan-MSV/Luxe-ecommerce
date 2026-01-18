import { initializeApp } from "firebase/app";
import { getAuth, signInWithEmailAndPassword, createUserWithEmailAndPassword, onAuthStateChanged } from "firebase/auth";

// TODO: User must replace this with their own config
const firebaseConfig = {
    apiKey: "AIzaSyAYjEA9QnBB4Dyp8SMIyLtKBgfwNz8k_Xs",
    authDomain: "ecommerce-27c1f.firebaseapp.com",
    projectId: "ecommerce-27c1f",
    storageBucket: "ecommerce-27c1f.firebasestorage.app",
    messagingSenderId: "719137374674",
    appId: "1:719137374674:web:60460b8fb2c7107158080b",
    measurementId: "G-JJ02BHMB6G"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);

export function setupAuthListener() {
    onAuthStateChanged(auth, (user) => {
        const loginBtn = document.querySelector('a[href="/login.html"]');
        if (loginBtn) {
            if (user) {
                loginBtn.href = "#";
                loginBtn.innerText = "Log Out";
                loginBtn.addEventListener('click', () => auth.signOut());
            } else {
                loginBtn.href = "/login.html";
                loginBtn.innerText = "Sign In";
            }
        }
    });
}
