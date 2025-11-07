// HeriTrail Configuration Template
// Copy this file to config.js and fill in your credentials

const config = {
    // Firebase Configuration
    // Get these values from your Firebase Console:
    // 1. Go to https://console.firebase.google.com
    // 2. Create a new project or select existing
    // 3. Go to Project Settings > Service Accounts
    firebaseConfig: {
        apiKey: "YOUR_FIREBASE_API_KEY",
        authDomain: "YOUR_PROJECT_ID.firebaseapp.com",
        projectId: "YOUR_PROJECT_ID",
        storageBucket: "YOUR_PROJECT_ID.firebasestorage.app",
        messagingSenderId: "YOUR_MESSAGING_SENDER_ID",
        appId: "YOUR_APP_ID"
    },

    // Google Gemini API Key
    // Get this from: https://aistudio.google.com/app/apikey
    geminiApiKey: "YOUR_GEMINI_API_KEY",

    // Optional: Firebase Custom Auth Token
    // Leave as null if using anonymous authentication
    initialAuthToken: null,

    // App Configuration
    appId: "heritrail-app"
};

// Inject configuration into window object
window.__firebase_config = JSON.stringify(config.firebaseConfig);
window.__initial_auth_token = config.initialAuthToken;
window.__app_id = config.appId;

// Make API key available globally
window.GEMINI_API_KEY = config.geminiApiKey;
