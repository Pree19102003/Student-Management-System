/**
 * ==============================================================================
 * API Communication Layer (api.js)
 * ==============================================================================
 * Provides reusable functions for communicating with the Django REST Framework
 * backend using the standard browser Fetch API.
 *
 * Concepts Taught:
 * 1. HTTP Methods (GET, POST, PUT, DELETE) and headers ('Content-Type: application/json').
 * 2. Promises and async/await syntax in modern JavaScript.
 * 3. Translating server status codes (200, 201, 204, 400, 500) into clean client results.
 * 4. Error extraction for user feedback (network failures vs. validation errors).
 * ==============================================================================
 */

class ApiService {
  constructor() {
    this.baseUrl = window.APP_CONFIG.getApiBaseUrl();
  }

  /**
   * Internal helper method to send HTTP requests and handle standard responses.
   *
   * @param {string} endpoint - Relative path (e.g., '/students/')
   * @param {object} options - Fetch options (method, headers, body)
   * @returns {Promise<any>} - Parsed JSON data or throws a structured error
   */
  async request(endpoint, options = {}) {
    const url = `${this.baseUrl}${endpoint}`;

    const defaultHeaders = {
      "Accept": "application/json",
      "Content-Type": "application/json",
    };

    const config = {
      ...options,
      headers: {
        ...defaultHeaders,
        ...options.headers,
      },
    };

    try {
      // Send the HTTP request over the network
      const response = await fetch(url, config);

      // Handle 204 No Content (standard for successful DELETE requests)
      if (response.status === 204) {
        return { success: true };
      }

      // Parse JSON response body if present
      let data = null;
      const contentType = response.headers.get("content-type");
      if (contentType && contentType.includes("application/json")) {
        data = await response.json();
      }

      // Check if HTTP status code indicates success (status in range 200-299)
      if (response.ok) {
        return data;
      }

      // Handle validation errors from Django REST Framework (400 Bad Request)
      if (response.status === 400 && data) {
        const error = new Error("Validation Error");
        error.validationErrors = data;
        error.status = 400;
        throw error;
      }

      // Handle 404 Not Found
      if (response.status === 404) {
        const error = new Error(data?.detail || "The requested resource was not found.");
        error.status = 404;
        throw error;
      }

      // Handle server errors (500 Internal Server Error, etc.)
      const serverErrorMessage =
        data?.detail || `Server error (${response.status}): Please check backend logs.`;
      const error = new Error(serverErrorMessage);
      error.status = response.status;
      throw error;
    } catch (err) {
      // Handle network dropouts or CORS blocking
      if (err.name === "TypeError" && err.message.includes("fetch")) {
        const networkError = new Error(
          "Network Error: Unable to reach the backend server. " +
          "Ensure your Django backend is running and CORS allows this origin."
        );
        networkError.status = 0;
        throw networkError;
      }
      throw err;
    }
  }

  /**
   * Check backend health and database connectivity.
   * GET /api/health/
   */
  async checkHealth() {
    return await this.request("/health/");
  }

  /**
   * Fetch aggregated statistics for the dashboard.
   * GET /api/dashboard/stats/
   */
  async getDashboardStats() {
    return await this.request("/dashboard/stats/");
  }

  /**
   * Fetch student list with optional search query and department filter.
   * GET /api/students/?search=...&department=...
   *
   * @param {string} search - Search query matching name, student_id, or email
   * @param {string} department - Department filter
   */
  async getStudents(search = "", department = "") {
    const params = new URLSearchParams();
    if (search.trim()) {
      params.append("search", search.trim());
    }
    if (department.trim()) {
      params.append("department", department.trim());
    }

    const queryString = params.toString() ? `?${params.toString()}` : "";
    return await this.request(`/students/${queryString}`);
  }

  /**
   * Fetch a single student record by primary key ID.
   * GET /api/students/{id}/
   *
   * @param {number|string} id - Database ID of the student
   */
  async getStudentById(id) {
    return await this.request(`/students/${id}/`);
  }

  /**
   * Create a new student record.
   * POST /api/students/
   *
   * @param {object} studentData - Student payload
   */
  async createStudent(studentData) {
    return await this.request("/students/", {
      method: "POST",
      body: JSON.stringify(studentData),
    });
  }

  /**
   * Update an existing student record completely.
   * PUT /api/students/{id}/
   *
   * @param {number|string} id - Database ID
   * @param {object} studentData - Updated student payload
   */
  async updateStudent(id, studentData) {
    return await this.request(`/students/${id}/`, {
      method: "PUT",
      body: JSON.stringify(studentData),
    });
  }

  /**
   * Delete a student record from the database.
   * DELETE /api/students/{id}/
   *
   * @param {number|string} id - Database ID
   */
  async deleteStudent(id) {
    return await this.request(`/students/${id}/`, {
      method: "DELETE",
    });
  }
}

// Instantiate and attach to window for global access
window.apiService = new ApiService();
