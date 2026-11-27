/**
 * ==============================================================================
 * Dashboard Controller (dashboard.js)
 * ==============================================================================
 * Manages statistics rendering, health checks, and recent student activity
 * on the index.html dashboard view.
 * ==============================================================================
 */

document.addEventListener("DOMContentLoaded", () => {
  initializeDashboard();
});

async function initializeDashboard() {
  await verifyBackendHealth();
  await loadDashboardStatistics();
}

/**
 * Checks server health and updates the live connection indicator pill.
 */
async function verifyBackendHealth() {
  const connectionPill = document.getElementById("connectionStatus");
  const connectionText = document.getElementById("connectionText");

  try {
    const health = await window.apiService.checkHealth();
    if (health.status === "ok") {
      connectionPill.className = "connection-pill online";
      connectionText.textContent = `Online (${health.engine})`;
    } else {
      connectionPill.className = "connection-pill offline";
      connectionText.textContent = "DB Error";
    }
  } catch (err) {
    connectionPill.className = "connection-pill offline";
    connectionText.textContent = "Offline";
    console.warn("Backend offline or unreachable:", err.message);
  }
}

/**
 * Fetches aggregated statistics from GET /api/dashboard/stats/ and populates UI.
 */
async function loadDashboardStatistics() {
  const totalCountEl = document.getElementById("totalStudentsCount");
  const deptCountEl = document.getElementById("totalDepartmentsCount");
  const seniorCountEl = document.getElementById("seniorStudentsCount");
  const deptListEl = document.getElementById("departmentStatsList");
  const yearListEl = document.getElementById("yearStatsList");
  const recentTableBody = document.getElementById("recentStudentsTableBody");

  try {
    const stats = await window.apiService.getDashboardStats();

    // 1. Update Metrics Cards
    const total = stats.total_students || 0;
    totalCountEl.textContent = total;
    deptCountEl.textContent = stats.departments.length;

    // Count 4th year students (seniors)
    const seniorYear = stats.year_distribution.find((y) => y.year_of_study === 4);
    seniorCountEl.textContent = seniorYear ? seniorYear.count : 0;

    // 2. Render Department Distribution Bars
    deptListEl.innerHTML = "";
    if (stats.departments.length === 0) {
      deptListEl.innerHTML = `<p class="empty-state">No department enrollment data yet.</p>`;
    } else {
      stats.departments.forEach((dept) => {
        const percentage = total > 0 ? Math.round((dept.count / total) * 100) : 0;
        const item = document.createElement("div");
        item.className = "stat-bar-item";
        item.innerHTML = `
          <div class="stat-bar-label">
            <span>${escapeHtml(dept.department)}</span>
            <span><strong>${dept.count}</strong> (${percentage}%)</span>
          </div>
          <div class="stat-bar-track">
            <div class="stat-bar-fill" style="width: ${percentage}%"></div>
          </div>
        `;
        deptListEl.appendChild(item);
      });
    }

    // 3. Render Year of Study Distribution Bars
    yearListEl.innerHTML = "";
    const yearLabels = {
      1: "Year 1 (Freshman)",
      2: "Year 2 (Sophomore)",
      3: "Year 3 (Junior)",
      4: "Year 4 (Senior)",
    };

    if (stats.year_distribution.length === 0) {
      yearListEl.innerHTML = `<p class="empty-state">No student year data available.</p>`;
    } else {
      stats.year_distribution.forEach((yr) => {
        const percentage = total > 0 ? Math.round((yr.count / total) * 100) : 0;
        const label = yearLabels[yr.year_of_study] || `Year ${yr.year_of_study}`;
        const item = document.createElement("div");
        item.className = "stat-bar-item";
        item.innerHTML = `
          <div class="stat-bar-label">
            <span>${label}</span>
            <span><strong>${yr.count}</strong> (${percentage}%)</span>
          </div>
          <div class="stat-bar-track">
            <div class="stat-bar-fill" style="width: ${percentage}%; background: linear-gradient(90deg, #10b981, #34d399);"></div>
          </div>
        `;
        yearListEl.appendChild(item);
      });
    }

    // 4. Render Recent Students Table
    recentTableBody.innerHTML = "";
    if (!stats.recent_students || stats.recent_students.length === 0) {
      recentTableBody.innerHTML = `
        <tr>
          <td colspan="5" class="empty-state">No students registered yet. Click "Students" to add one!</td>
        </tr>
      `;
    } else {
      stats.recent_students.forEach((student) => {
        const dateStr = new Date(student.created_at).toLocaleDateString();
        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td><strong>${escapeHtml(student.student_id)}</strong></td>
          <td>${escapeHtml(student.full_name)}</td>
          <td><span class="badge badge-blue">${escapeHtml(student.department)}</span></td>
          <td>Year ${student.year_of_study}</td>
          <td>${dateStr}</td>
        `;
        recentTableBody.appendChild(tr);
      });
    }
  } catch (err) {
    showToast(err.message, "error");
    recentTableBody.innerHTML = `
      <tr>
        <td colspan="5" style="text-align:center; color: var(--danger); padding: 24px;">
          Failed to load dashboard data. Ensure the Django server is running.
        </td>
      </tr>
    `;
  }
}

/**
 * Utility: Sanitizes strings to prevent XSS.
 */
function escapeHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

/**
 * Utility: Displays a toast notification.
 */
function showToast(message, type = "info") {
  const container = document.getElementById("toastContainer");
  if (!container) return;

  const toast = document.createElement("div");
  toast.className = `toast toast-${type}`;
  toast.innerHTML = `
    <span>${escapeHtml(message)}</span>
    <button style="background:none; border:none; cursor:pointer; color:inherit; font-weight:bold;">&times;</button>
  `;

  toast.querySelector("button").onclick = () => toast.remove();
  container.appendChild(toast);

  setTimeout(() => {
    toast.remove();
  }, 4500);
}
