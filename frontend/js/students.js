/**
 * ==============================================================================
 * Students Management Controller (students.js)
 * ==============================================================================
 * Manages full CRUD operations for students:
 * - Listing students in a responsive table
 * - Search query filtering (with debounce)
 * - Department filtering
 * - Add new student modal & validation
 * - Edit existing student modal
 * - View student details modal
 * - Delete confirmation modal
 * - Toast notifications and error feedback
 * ==============================================================================
 */

let allStudents = [];
let debounceTimer = null;
let currentDeleteStudentId = null;

document.addEventListener("DOMContentLoaded", () => {
  initializeStudentsPage();
});

async function initializeStudentsPage() {
  setupEventListeners();
  await verifyBackendHealth();
  await loadStudentsList();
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
  }
}

/**
 * Sets up user interaction event listeners.
 */
function setupEventListeners() {
  // Search input debounced listener
  const searchInput = document.getElementById("searchInput");
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(() => {
        loadStudentsList();
      }, 300);
    });
  }

  // Department filter dropdown listener
  const deptFilter = document.getElementById("departmentFilter");
  if (deptFilter) {
    deptFilter.addEventListener("change", () => {
      loadStudentsList();
    });
  }

  // Add Student button
  const addBtn = document.getElementById("openAddModalBtn");
  if (addBtn) {
    addBtn.addEventListener("click", () => openStudentFormModal());
  }

  // Student Form submit (Add or Edit)
  const studentForm = document.getElementById("studentForm");
  if (studentForm) {
    studentForm.addEventListener("submit", handleStudentFormSubmit);
  }

  // Delete Confirm button
  const confirmDeleteBtn = document.getElementById("confirmDeleteBtn");
  if (confirmDeleteBtn) {
    confirmDeleteBtn.addEventListener("click", handleConfirmDelete);
  }
}

/**
 * Loads students from GET /api/students/ and renders table rows.
 */
async function loadStudentsList() {
  const searchInput = document.getElementById("searchInput");
  const deptFilter = document.getElementById("departmentFilter");
  const tableBody = document.getElementById("studentsTableBody");

  const search = searchInput ? searchInput.value : "";
  const department = deptFilter ? deptFilter.value : "";

  tableBody.innerHTML = `
    <tr>
      <td colspan="7" style="text-align:center; padding: 32px;">
        <div class="spinner" style="margin: 0 auto 12px;"></div>
        <p style="color: var(--text-muted);">Fetching students from server...</p>
      </td>
    </tr>
  `;

  try {
    allStudents = await window.apiService.getStudents(search, department);
    renderStudentsTable(allStudents);
  } catch (err) {
    tableBody.innerHTML = `
      <tr>
        <td colspan="7" style="text-align:center; color: var(--danger); padding: 32px;">
          <strong>Error loading students:</strong> ${escapeHtml(err.message)}
        </td>
      </tr>
    `;
    showToast(err.message, "error");
  }
}

/**
 * Renders the array of student objects into the HTML table.
 */
function renderStudentsTable(students) {
  const tableBody = document.getElementById("studentsTableBody");
  const countBadge = document.getElementById("studentCountBadge");
  if (countBadge) {
    countBadge.textContent = `${students.length} record(s)`;
  }

  if (students.length === 0) {
    tableBody.innerHTML = `
      <tr>
        <td colspan="7" class="empty-state">
          <div class="empty-state-icon">📋</div>
          <h3>No students found</h3>
          <p>Try clearing your search filters or click "Add New Student".</p>
        </td>
      </tr>
    `;
    return;
  }

  tableBody.innerHTML = "";
  students.forEach((student) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${escapeHtml(student.student_id)}</strong></td>
      <td>${escapeHtml(student.full_name)}</td>
      <td><span class="badge badge-blue">${escapeHtml(student.department)}</span></td>
      <td>Year ${student.year_of_study}</td>
      <td>${escapeHtml(student.email)}</td>
      <td>${escapeHtml(student.phone_number || "—")}</td>
      <td>
        <div style="display: flex; gap: 6px;">
          <button class="btn btn-secondary btn-sm" onclick="viewStudentDetails(${student.id})" title="View Details">
            👁️ View
          </button>
          <button class="btn btn-secondary btn-sm" onclick="openStudentFormModal(${student.id})" title="Edit Student">
            ✏️ Edit
          </button>
          <button class="btn btn-danger btn-sm" onclick="openDeleteModal(${student.id}, '${escapeHtml(student.full_name)}')" title="Delete Student">
            🗑️ Delete
          </button>
        </div>
      </td>
    `;
    tableBody.appendChild(tr);
  });
}

/**
 * Opens the Add or Edit Student modal.
 * If studentId is supplied, it switches to Edit mode and fetches data.
 */
async function openStudentFormModal(studentId = null) {
  clearFormValidationErrors();
  const modal = document.getElementById("studentModal");
  const modalTitle = document.getElementById("studentModalTitle");
  const form = document.getElementById("studentForm");
  const saveBtn = document.getElementById("saveStudentBtn");

  form.reset();
  document.getElementById("studentDbId").value = "";

  if (studentId) {
    modalTitle.textContent = "Edit Student";
    saveBtn.textContent = "Save Changes";

    try {
      const student = await window.apiService.getStudentById(studentId);
      document.getElementById("studentDbId").value = student.id;
      document.getElementById("studentIdInput").value = student.student_id;
      document.getElementById("fullNameInput").value = student.full_name;
      document.getElementById("emailInput").value = student.email;
      document.getElementById("phoneInput").value = student.phone_number || "";
      document.getElementById("deptSelect").value = student.department;
      document.getElementById("yearSelect").value = student.year_of_study;
    } catch (err) {
      showToast("Failed to fetch student details: " + err.message, "error");
      return;
    }
  } else {
    modalTitle.textContent = "Add New Student";
    saveBtn.textContent = "Create Student";
  }

  modal.classList.add("active");
}

/**
 * Closes any active modal.
 */
function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.classList.remove("active");
  }
}

/**
 * Handles submission of the Add/Edit form.
 */
async function handleStudentFormSubmit(event) {
  event.preventDefault();
  clearFormValidationErrors();

  const id = document.getElementById("studentDbId").value;
  const studentData = {
    student_id: document.getElementById("studentIdInput").value.trim(),
    full_name: document.getElementById("fullNameInput").value.trim(),
    email: document.getElementById("emailInput").value.trim(),
    phone_number: document.getElementById("phoneInput").value.trim(),
    department: document.getElementById("deptSelect").value,
    year_of_study: parseInt(document.getElementById("yearSelect").value, 10),
  };

  const saveBtn = document.getElementById("saveStudentBtn");
  const originalText = saveBtn.textContent;
  saveBtn.disabled = true;
  saveBtn.textContent = "Saving...";

  try {
    if (id) {
      // Update existing student: PUT /api/students/{id}/
      await window.apiService.updateStudent(id, studentData);
      showToast("Student updated successfully!", "success");
    } else {
      // Create new student: POST /api/students/
      await window.apiService.createStudent(studentData);
      showToast("Student created successfully!", "success");
    }

    closeModal("studentModal");
    await loadStudentsList();
  } catch (err) {
    if (err.validationErrors) {
      displayValidationErrors(err.validationErrors);
      showToast("Please check the form for validation errors.", "warning");
    } else {
      showToast(err.message, "error");
    }
  } finally {
    saveBtn.disabled = false;
    saveBtn.textContent = originalText;
  }
}

/**
 * Maps Django REST Framework validation errors onto form inputs.
 */
function displayValidationErrors(errors) {
  for (const [field, messages] of Object.entries(errors)) {
    const errorEl = document.getElementById(`${field}Error`);
    const groupEl = document.getElementById(`${field}Group`);
    if (errorEl) {
      errorEl.textContent = Array.isArray(messages) ? messages.join(" ") : messages;
    }
    if (groupEl) {
      groupEl.classList.add("has-error");
    }
  }
}

/**
 * Clears form validation error markers.
 */
function clearFormValidationErrors() {
  document.querySelectorAll(".form-group").forEach((grp) => {
    grp.classList.remove("has-error");
  });
  document.querySelectorAll(".form-text-error").forEach((el) => {
    el.textContent = "";
  });
}

/**
 * Opens the Details modal to inspect a student's full record.
 */
async function viewStudentDetails(studentId) {
  try {
    const student = await window.apiService.getStudentById(studentId);
    document.getElementById("detailStudentId").textContent = student.student_id;
    document.getElementById("detailFullName").textContent = student.full_name;
    document.getElementById("detailEmail").textContent = student.email;
    document.getElementById("detailPhone").textContent = student.phone_number || "None provided";
    document.getElementById("detailDepartment").textContent = student.department;
    document.getElementById("detailYear").textContent = `Year ${student.year_of_study}`;
    document.getElementById("detailCreatedAt").textContent = new Date(student.created_at).toLocaleString();
    document.getElementById("detailUpdatedAt").textContent = new Date(student.updated_at).toLocaleString();

    document.getElementById("detailsModal").classList.add("active");
  } catch (err) {
    showToast("Failed to load details: " + err.message, "error");
  }
}

/**
 * Opens delete confirmation dialog.
 */
function openDeleteModal(studentId, studentName) {
  currentDeleteStudentId = studentId;
  document.getElementById("deleteStudentName").textContent = studentName;
  document.getElementById("deleteModal").classList.add("active");
}

/**
 * Confirms and executes deletion via DELETE /api/students/{id}/
 */
async function handleConfirmDelete() {
  if (!currentDeleteStudentId) return;

  const confirmBtn = document.getElementById("confirmDeleteBtn");
  const originalText = confirmBtn.textContent;
  confirmBtn.disabled = true;
  confirmBtn.textContent = "Deleting...";

  try {
    await window.apiService.deleteStudent(currentDeleteStudentId);
    showToast("Student deleted successfully.", "success");
    closeModal("deleteModal");
    currentDeleteStudentId = null;
    await loadStudentsList();
  } catch (err) {
    showToast("Delete failed: " + err.message, "error");
  } finally {
    confirmBtn.disabled = false;
    confirmBtn.textContent = originalText;
  }
}

/**
 * Utility: Sanitizes HTML.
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
