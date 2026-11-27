/**
 * ==============================================================================
 * Frontend Configuration (config.js)
 * ==============================================================================
 * This file centralizes the backend API endpoint URL for the entire frontend.
 *
 * For Local Development:
 * - If running via VS Code Live Server or python -m http.server (localhost / 127.0.0.1),
 *   it automatically points to your local Django server: http://127.0.0.1:8000/api
 *
 * For Production Deployment on Netlify:
 * - Update the PRODUCTION_API_URL variable below with your live Render backend URL:
 *   e.g., 'https://student-management-backend.onrender.com/api'
 * ==============================================================================
 */

const CONFIG = {
  // Replace this with your actual deployed Render service URL when deploying to Netlify:
  PRODUCTION_API_URL: "https://student-management-backend.onrender.com/api",

  // Local Django server default URL:
  LOCAL_API_URL: "http://127.0.0.1:8000/api",

  /**
   * Determine the API base URL based on current host environment.
   */
  getApiBaseUrl() {
    const isLocalhost = Boolean(
      window.location.hostname === "localhost" ||
      window.location.hostname === "127.0.0.1" ||
      window.location.hostname === "" || // Opened directly via file:// protocol
      window.location.protocol === "file:"
    );

    // If local, use the local Django backend; otherwise, use the production Render backend
    return isLocalhost ? this.LOCAL_API_URL : this.PRODUCTION_API_URL;
  },
};

// Export configuration globally for use in api.js and UI controllers
window.APP_CONFIG = CONFIG;
