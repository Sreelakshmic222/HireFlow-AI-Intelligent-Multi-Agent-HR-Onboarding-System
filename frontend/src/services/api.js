
const API_BASE_URL = 'http://127.0.0.1:8001'

async function request(endpoint, options = {}) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    const message =
      typeof data.detail === 'string'
        ? data.detail
        : data.detail?.message || `Request failed (${response.status})`

    throw new Error(message)
  }

  return data
}

export const api = {
  // Employee APIs
  getEmployees: () => request('/api/employees/'),

  getEmployee: (employeeId) =>
    request(`/api/employees/${encodeURIComponent(employeeId)}`),

  createEmployee: (employee) =>
    request('/api/employees/', {
      method: 'POST',
      body: JSON.stringify(employee),
    }),

  // Onboarding task APIs
  getTasks: (employeeId) =>
    request(`/api/tasks/${encodeURIComponent(employeeId)}`),

  updateTaskStatus: (employeeId, taskId, status) =>
    request(
      `/api/tasks/${encodeURIComponent(employeeId)}/${encodeURIComponent(taskId)}`,
      {
        method: 'PATCH',
        body: JSON.stringify({ status }),
      }
    ),

  // Welcome email APIs
  getWelcomeEmailDraft: (employeeId) =>
    request(`/api/emails/${encodeURIComponent(employeeId)}`),

  // IT access APIs
  getITAccessRequests: (employeeId) =>
    request(`/api/it-access/${encodeURIComponent(employeeId)}`),

  // HR Approval APIs
  reviewITAccessRequest: (requestId, decision, approverId, comment) =>
    request(`/api/approvals/${encodeURIComponent(requestId)}`, {
      method: 'POST',
      body: JSON.stringify({
        decision,
        approver_id: approverId,
        comment,
      }),
    }),

  getApprovalHistory: (requestId) =>
    request(
      `/api/approvals/${encodeURIComponent(requestId)}/history`
    ),
}
