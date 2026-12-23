
import { useEffect, useState } from 'react'
import {
  Activity,
  Bot,
  BriefcaseBusiness,
  CalendarDays,
  CheckCircle2,
  ChevronRight,
  CircleAlert,
  ClipboardList,
  LayoutDashboard,
  Menu,
  Search,
  Users,
  UserPlus,
  X,
} from 'lucide-react'
import { api } from './services/api'
import './App.css'
import { Mail, Monitor, UserRound, ShieldCheck } from 'lucide-react'

function App() {
  const [activePage, setActivePage] = useState('Overview')
  const [employees, setEmployees] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [search, setSearch] = useState('')
  const [sidebarOpen, setSidebarOpen] = useState(false)

  async function loadEmployees(showLoading = false) {
    try {
      if (showLoading) {
        setLoading(true)
      }

      setError('')

      const result = await api.getEmployees()
      setEmployees(result.employees || [])
    } catch (err) {
      setError(err.message || 'Unable to load employees.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    let cancelled = false

    async function fetchEmployees() {
      try {
        const result = await api.getEmployees()

        if (!cancelled) {
          setEmployees(result.employees || [])
          setError('')
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || 'Unable to load employees.')
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    fetchEmployees()

    return () => {
      cancelled = true
    }
  }, [])

  const filteredEmployees = employees.filter((employee) => {
    const term = search.trim().toLowerCase()

    return (
      employee.employee_name?.toLowerCase().includes(term) ||
      employee.employee_id?.toLowerCase().includes(term) ||
      employee.email?.toLowerCase().includes(term) ||
      employee.job_role?.toLowerCase().includes(term)
    )
  })

  const completedEmployees = employees.filter(
    (employee) => employee.onboarding_status === 'completed',
  ).length

  const pendingEmployees = employees.filter(
    (employee) => employee.onboarding_status !== 'completed',
  ).length

  const navigation = [
    { label: 'Overview', icon: LayoutDashboard },
    { label: 'Employees', icon: Users },
    { label: 'Onboarding Tasks', icon: ClipboardList },
    { label: 'Employee Details', icon: UserRound },
    { label: 'HR Approvals', icon: ShieldCheck },
  ]

  function navigate(page) {
    setActivePage(page)
    setSidebarOpen(false)
  }

  return (
    <div className="app-shell">
      {sidebarOpen && (
        <button
          className="sidebar-overlay"
          aria-label="Close navigation"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      <aside className={`sidebar ${sidebarOpen ? 'sidebar-open' : ''}`}>
        <div className="brand">
          <div className="brand-icon">
            <Bot size={25} />
          </div>

          <div>
            <h2>
              HireFlow<span>AI</span>
            </h2>
            <p>INTELLIGENT HR PLATFORM</p>
          </div>

          <button
            className="mobile-close"
            onClick={() => setSidebarOpen(false)}
            aria-label="Close menu"
          >
            <X size={20} />
          </button>
        </div>

        <div className="nav-section">
          <p className="nav-heading">WORKSPACE</p>

          {navigation.map(({ label, icon: Icon }) => (
            <button
              key={label}
              className={`nav-item ${activePage === label ? 'active' : ''}`}
              onClick={() => navigate(label)}
            >
              <Icon size={19} />
              <span>{label}</span>

              {activePage === label && <ChevronRight size={16} />}
            </button>
          ))}
        </div>

        <div className="sidebar-bottom">
          <div className="ai-card">
            <div className="ai-card-icon">
              <Bot size={20} />
            </div>
            <h4>Powered by AI</h4>
            <p>Intelligent onboarding and HR automation.</p>
          </div>

          <div className="profile">
            <div className="avatar">HR</div>
            <div>
              <strong>HR Administrator</strong>
              <span>Demo Workspace</span>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="mobile-menu"
              onClick={() => setSidebarOpen(true)}
              aria-label="Open menu"
            >
              <Menu size={22} />
            </button>

            <div>
              <p className="breadcrumb">Workspace / {activePage}</p>
              <h1>{activePage}</h1>
            </div>
          </div>

          <div className="topbar-right">
            <div className="system-status">
              <span className="status-dot" />
              HR Workspace
            </div>

            <div className="top-avatar">HR</div>
          </div>
        </header>

        <div className="page-container">
          {activePage === 'Overview' ? (
            <Overview
              employees={employees}
              loading={loading}
              error={error}
              completedEmployees={completedEmployees}
              pendingEmployees={pendingEmployees}
              onRetry={() => loadEmployees(true)}
              onNavigate={navigate}
            />
          ) : activePage === 'Employees' ? (
            <EmployeesPage
              employees={filteredEmployees}
              loading={loading}
              error={error}
              search={search}
              setSearch={setSearch}
              onRetry={() => loadEmployees(true)}
            />
          ) : activePage === 'Onboarding Tasks' ? (
            <OnboardingTasksPage employees={employees} />
          ) : (
            <EmployeeDetailsPage employees={employees} />
          )}
        </div>
      </main>
    </div>
  )
}

function Overview({
  employees,
  loading,
  error,
  completedEmployees,
  pendingEmployees,
  onRetry,
  onNavigate,
}) {
  return (
    <>
      <div className="welcome-section">
        <div>
          <p className="eyebrow">HR MANAGEMENT CENTER</p>
          <h2>Welcome to HireFlow AI 👋</h2>
          <p>
            Manage your workforce and onboarding activities in one place.
          </p>
        </div>

        <button
          className="primary-button"
          onClick={() => onNavigate('Employees')}
        >
          <UserPlus size={17} />
          View employees
        </button>
      </div>

      {error && <ErrorMessage message={error} onRetry={onRetry} />}

      <section className="stats-grid">
        <StatCard
          icon={Users}
          label="Total employees"
          value={loading ? '—' : employees.length}
          color="blue"
          description="Registered in the system"
        />

        <StatCard
          icon={Activity}
          label="Active onboarding"
          value={loading ? '—' : pendingEmployees}
          color="purple"
          description="Not yet completed"
        />

        <StatCard
          icon={CheckCircle2}
          label="Completed onboarding"
          value={loading ? '—' : completedEmployees}
          color="green"
          description="Marked as completed"
        />

        <StatCard
          icon={CalendarDays}
          label="Today's workspace"
          value="HR"
          color="orange"
          description="Employee management"
        />
      </section>

      <section className="content-grid">
        <div className="panel employee-panel">
          <div className="panel-header">
            <div>
              <h3>Recent employees</h3>
              <p>Recently registered employees</p>
            </div>

            <button
              className="text-button"
              onClick={() => onNavigate('Employees')}
            >
              View all <ChevronRight size={16} />
            </button>
          </div>

          {loading ? (
            <div className="empty-state">Loading employees...</div>
          ) : employees.length === 0 ? (
            <div className="empty-state">
              No employees registered yet.
            </div>
          ) : (
            <div className="employee-list">
              {employees.slice(0, 5).map((employee) => (
                <EmployeeRow
                  key={employee.employee_id}
                  employee={employee}
                />
              ))}
            </div>
          )}
        </div>

        <div className="panel activity-panel">
          <div className="panel-header">
            <div>
              <h3>Platform overview</h3>
              <p>HireFlow AI capabilities</p>
            </div>

            <div className="panel-icon">
              <BriefcaseBusiness size={19} />
            </div>
          </div>

          <div className="capability-item">
            <div className="capability-icon blue">
              <Users size={18} />
            </div>
            <div>
              <strong>Employee management</strong>
              <span>PostgreSQL-backed employee records</span>
            </div>
          </div>

          <div className="capability-item">
            <div className="capability-icon purple">
              <Bot size={18} />
            </div>
            <div>
              <strong>Multi-agent HR assistant</strong>
              <span>Google ADK and NVIDIA NIM</span>
            </div>
          </div>

          <div className="capability-item">
            <div className="capability-icon green">
              <CheckCircle2 size={18} />
            </div>
            <div>
              <strong>Automated onboarding</strong>
              <span>Task tracking and workflow management</span>
            </div>
          </div>

          <div className="capability-item">
            <div className="capability-icon orange">
              <Activity size={18} />
            </div>
            <div>
              <strong>Policy knowledge base</strong>
              <span>Pinecone-powered HR policy RAG</span>
            </div>
          </div>
        </div>
      </section>
    </>
  )
}

function EmployeesPage({
  employees,
  loading,
  error,
  search,
  setSearch,
  onRetry,
}) {
  const [showForm, setShowForm] = useState(false)
  const [submitting, setSubmitting] = useState(false)
  const [formError, setFormError] = useState('')
  const [success, setSuccess] = useState('')

  const [formData, setFormData] = useState({
    employee_name: '',
    email: '',
    job_role: '',
    start_date: '',
  })

  function handleChange(event) {
    const { name, value } = event.target

    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }))
  }

  async function handleSubmit(event) {
    event.preventDefault()

    if (submitting) return

    setSubmitting(true)
    setFormError('')
    setSuccess('')

    try {
      await api.createEmployee(formData)

      setSuccess('Employee registered successfully!')

      setFormData({
        employee_name: '',
        email: '',
        job_role: '',
        start_date: '',
      })

      setShowForm(false)

      await onRetry()
    } catch (err) {
      setFormError(err.message || 'Unable to register employee.')
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <>
      <div className="welcome-section">
        <div>
          <p className="eyebrow">WORKFORCE DIRECTORY</p>
          <h2>Employee management</h2>
          <p>View and manage registered employee records.</p>
        </div>

        <button
          className="primary-button"
          onClick={() => {
            setShowForm((previous) => !previous)
            setFormError('')
            setSuccess('')
          }}
        >
          <UserPlus size={17} />
          {showForm ? 'Cancel' : 'Add Employee'}
        </button>
      </div>

      {success && (
        <div className="success-message">
          <CheckCircle2 size={18} />
          {success}
        </div>
      )}

      {showForm && (
        <div className="panel registration-panel">
          <div className="panel-header">
            <div>
              <h3>Register a new employee</h3>
              <p>Enter the employee's onboarding information.</p>
            </div>
          </div>

          {formError && (
            <div className="error-message">
              <CircleAlert size={18} />
              <span>{formError}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="employee-form">
            <div className="form-grid">
              <div className="form-group">
                <label htmlFor="employee_name">Employee name</label>
                <input
                  id="employee_name"
                  name="employee_name"
                  value={formData.employee_name}
                  onChange={handleChange}
                  placeholder="Enter full name"
                  minLength={2}
                  maxLength={100}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="email">Email address</label>
                <input
                  id="email"
                  name="email"
                  type="email"
                  value={formData.email}
                  onChange={handleChange}
                  placeholder="employee@example.com"
                  minLength={5}
                  maxLength={150}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="job_role">Job role</label>
                <input
                  id="job_role"
                  name="job_role"
                  value={formData.job_role}
                  onChange={handleChange}
                  placeholder="e.g. Python Developer"
                  minLength={2}
                  maxLength={100}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="start_date">Joining date</label>
                <input
                  id="start_date"
                  name="start_date"
                  type="date"
                  value={formData.start_date}
                  onChange={handleChange}
                  required
                />
              </div>
            </div>

            <div className="form-actions">
              <button
                type="button"
                className="secondary-button"
                onClick={() => setShowForm(false)}
                disabled={submitting}
              >
                Cancel
              </button>

              <button
                type="submit"
                className="primary-button"
                disabled={submitting}
              >
                <UserPlus size={17} />
                {submitting ? 'Registering...' : 'Register Employee'}
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="panel directory-panel">
        <div className="directory-toolbar">
          <div>
            <h3>All employees</h3>
            <p>Employee records retrieved from PostgreSQL</p>
          </div>

          <div className="search-box">
            <Search size={17} />
            <input
              type="search"
              placeholder="Search employees..."
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>
        </div>

        {error && <ErrorMessage message={error} onRetry={onRetry} />}

        {loading ? (
          <div className="empty-state">Loading employee records...</div>
        ) : employees.length === 0 ? (
          <div className="empty-state">
            <CircleAlert size={26} />
            <strong>No matching employees</strong>
            <span>Try another search term.</span>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>EMPLOYEE</th>
                  <th>EMPLOYEE ID</th>
                  <th>JOB ROLE</th>
                  <th>JOINING DATE</th>
                  <th>ONBOARDING STATUS</th>
                </tr>
              </thead>

              <tbody>
                {employees.map((employee) => (
                  <tr key={employee.employee_id}>
                    <td>
                      <div className="table-person">
                        <div className="person-avatar">
                          {employee.employee_name
                            ?.split(' ')
                            .map((part) => part[0])
                            .slice(0, 2)
                            .join('')
                            .toUpperCase()}
                        </div>

                        <div>
                          <strong>{employee.employee_name}</strong>
                          <span>{employee.email}</span>
                        </div>
                      </div>
                    </td>

                    <td>{employee.employee_id}</td>
                    <td>{employee.job_role}</td>
                    <td>{employee.start_date}</td>

                    <td>
                      <StatusBadge
                        status={employee.onboarding_status}
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </>
  )
}

// Onboarding task tracker
function OnboardingTasksPage({ employees }) {
  const [selectedEmployeeId, setSelectedEmployeeId] = useState('')
  const [tasks, setTasks] = useState([])
  const [loadingTasks, setLoadingTasks] = useState(false)
  const [updatingTask, setUpdatingTask] = useState('')
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const employeeId =
    employees.find(
      (employee) => employee.employee_id === selectedEmployeeId,
    )?.employee_id || employees[0]?.employee_id || ''

  const selectedEmployee = employees.find(
    (employee) => employee.employee_id === employeeId,
  )

  useEffect(() => {
    if (!employeeId) {
      return undefined
    }

    let cancelled = false

    async function fetchTasks() {
      try {
        setLoadingTasks(true)
        setError('')
        setSuccess('')

        const result = await api.getTasks(employeeId)

        if (!cancelled) {
          setTasks(result.tasks || [])
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || 'Unable to load onboarding tasks.')
          setTasks([])
        }
      } finally {
        if (!cancelled) {
          setLoadingTasks(false)
        }
      }
    }

    fetchTasks()

    return () => {
      cancelled = true
    }
  }, [employeeId])

  async function handleStatusChange(taskId, newStatus) {
    try {
      setUpdatingTask(taskId)
      setError('')
      setSuccess('')

      await api.updateTaskStatus(employeeId, taskId, newStatus)

      const result = await api.getTasks(employeeId)
      setTasks(result.tasks || [])

      setSuccess('Task status updated successfully!')
    } catch (err) {
      setError(err.message || 'Unable to update task status.')
    } finally {
      setUpdatingTask('')
    }
  }

  const completedCount = tasks.filter(
    (task) => task.status === 'completed',
  ).length

  const inProgressCount = tasks.filter(
    (task) => task.status === 'in_progress',
  ).length

  const pendingCount = tasks.filter(
    (task) => task.status === 'pending',
  ).length

  const progress =
    tasks.length > 0
      ? Math.round((completedCount / tasks.length) * 100)
      : 0

  return (
    <>
      <div className="welcome-section">
        <div>
          <p className="eyebrow">EMPLOYEE WORKFLOW</p>
          <h2>Onboarding task tracker</h2>
          <p>Track and manage employee onboarding progress.</p>
        </div>
      </div>

      {employees.length === 0 ? (
        <div className="panel empty-state">
          No employees available. Register an employee first.
        </div>
      ) : (
        <>
          <div className="panel task-filter-panel">
            <div className="form-group">
              <label htmlFor="task-employee">Select employee</label>

              <select
                id="task-employee"
                value={employeeId}
                onChange={(event) => {
                  setSelectedEmployeeId(event.target.value)
                  setTasks([])
                }}
              >
                {employees.map((employee) => (
                  <option
                    key={employee.employee_id}
                    value={employee.employee_id}
                  >
                    {employee.employee_name} ({employee.employee_id})
                  </option>
                ))}
              </select>
            </div>

            {selectedEmployee && (
              <div className="selected-employee-info">
                <strong>{selectedEmployee.employee_name}</strong>
                <span>{selectedEmployee.job_role}</span>
                <span>{selectedEmployee.email}</span>
              </div>
            )}
          </div>

          {error && (
            <div className="error-message">
              <CircleAlert size={18} />
              <span>{error}</span>
            </div>
          )}

          {success && (
            <div className="success-message">
              <CheckCircle2 size={18} />
              {success}
            </div>
          )}

          <section className="stats-grid task-stats-grid">
            <StatCard
              icon={CheckCircle2}
              label="Completed"
              value={loadingTasks ? '—' : completedCount}
              color="green"
              description="Tasks completed"
            />

            <StatCard
              icon={Activity}
              label="In progress"
              value={loadingTasks ? '—' : inProgressCount}
              color="purple"
              description="Currently being worked on"
            />

            <StatCard
              icon={CalendarDays}
              label="Pending"
              value={loadingTasks ? '—' : pendingCount}
              color="orange"
              description="Tasks awaiting completion"
            />

            <StatCard
              icon={ClipboardList}
              label="Total tasks"
              value={loadingTasks ? '—' : tasks.length}
              color="blue"
              description="Assigned onboarding tasks"
            />
          </section>

          <div className="panel task-progress-panel">
            <div className="panel-header">
              <div>
                <h3>Overall progress</h3>
                <p>
                  {completedCount} of {tasks.length} tasks completed
                </p>
              </div>

              <strong className="progress-percentage">
                {progress}%
              </strong>
            </div>

            <div
              className="progress-track"
              role="progressbar"
              aria-label="Onboarding completion progress"
              aria-valuenow={progress}
              aria-valuemin={0}
              aria-valuemax={100}
            >
              <div
                className="progress-fill"
                style={{ width: `${progress}%` }}
              />
            </div>
          </div>

          <div className="panel task-list-panel">
            <div className="panel-header">
              <div>
                <h3>Onboarding checklist</h3>
                <p>Update task statuses as onboarding progresses.</p>
              </div>
            </div>

            {loadingTasks ? (
              <div className="empty-state">
                Loading onboarding tasks...
              </div>
            ) : tasks.length === 0 ? (
              <div className="empty-state">
                No onboarding tasks found for this employee.
              </div>
            ) : (
              <div className="task-list">
                {tasks.map((task, index) => (
                  <div className="task-row" key={task.task_id}>
                    <div className="task-number">
                      {String(index + 1).padStart(2, '0')}
                    </div>

                    <div className="task-details">
                      <strong>{task.task_name}</strong>
                      <span>{task.task_id}</span>
                    </div>

                    <StatusBadge status={task.status} />

                    <div className="task-status-control">
                      <select
                        aria-label={`Update status for ${task.task_name}`}
                        value={task.status}
                        disabled={updatingTask === task.task_id}
                        onChange={(event) =>
                          handleStatusChange(
                            task.task_id,
                            event.target.value,
                          )
                        }
                      >
                        <option value="pending">Pending</option>
                        <option value="in_progress">In progress</option>
                        <option value="completed">Completed</option>
                      </select>

                      {updatingTask === task.task_id && (
                        <span className="updating-label">
                          Saving...
                        </span>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </>
      )}
    </>
  )
}

function EmployeeDetailsPage({ employees }) {
  const [selectedEmployeeId, setSelectedEmployeeId] = useState(
    employees[0]?.employee_id || '',
  )
  const [employee, setEmployee] = useState(null)
  const [tasks, setTasks] = useState([])
  const [emailDraft, setEmailDraft] = useState(null)
  const [itRequests, setItRequests] = useState([])
  const [loadingDetails, setLoadingDetails] = useState(false)
  const [error, setError] = useState('')
  const [reloadKey, setReloadKey] = useState(0)

  useEffect(() => {
    if (!selectedEmployeeId) {
      setEmployee(null)
      setTasks([])
      setEmailDraft(null)
      setItRequests([])
      return
    }

    let cancelled = false

    async function loadDetails() {
      setLoadingDetails(true)
      setError('')

      try {
        const results = await Promise.allSettled([
          api.getEmployee(selectedEmployeeId),
          api.getTasks(selectedEmployeeId),
          api.getWelcomeEmailDraft(selectedEmployeeId),
          api.getITAccessRequests(selectedEmployeeId),
        ])

        if (cancelled) return

        const [employeeResult, taskResult, emailResult, itResult] = results

        if (employeeResult.status === 'fulfilled') {
          setEmployee(employeeResult.value.employee || null)
        } else {
          setEmployee(null)
          setError(employeeResult.reason?.message || 'Unable to load employee.')
        }

        if (taskResult.status === 'fulfilled') {
          setTasks(taskResult.value.tasks || [])
        } else {
          setTasks([])
        }

        if (emailResult.status === 'fulfilled') {
          setEmailDraft(emailResult.value.email_draft || null)
        } else {
          setEmailDraft(null)
        }

        if (itResult.status === 'fulfilled') {
          setItRequests(itResult.value.requests || [])
        } else {
          setItRequests([])
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || 'Unable to load employee details.')
        }
      } finally {
        if (!cancelled) {
          setLoadingDetails(false)
        }
      }
    }

    loadDetails()

    return () => {
      cancelled = true
    }
  }, [selectedEmployeeId], reloadKey)

  const completedTasks = tasks.filter(
    (task) => task.status === 'completed',
  ).length

  const inProgressTasks = tasks.filter(
    (task) => task.status === 'in_progress',
  ).length

  const pendingTasks = tasks.filter(
    (task) => task.status === 'pending',
  ).length

  const progress = tasks.length
    ? Math.round((completedTasks / tasks.length) * 100)
    : 0

  if (employees.length === 0) {
    return (
      <div className="panel details-empty">
        <Users size={30} />
        <h3>No employees available</h3>
        <p>Register an employee before viewing employee details.</p>
      </div>
    )
  }

  return (
    <div className="employee-details-page">
      <div className="details-selector panel">
        <div>
          <h2>Employee Overview</h2>
          <p>Select an employee to view their onboarding information.</p>
        </div>

        <div className="form-group">
          <label htmlFor="details-employee">Select employee</label>
          <select
            id="details-employee"
            value={selectedEmployeeId}
            onChange={(event) => setSelectedEmployeeId(event.target.value)}
          >
            {employees.map((item) => (
              <option key={item.employee_id} value={item.employee_id}>
                {item.employee_name} ({item.employee_id})
              </option>
            ))}
          </select>
        </div>
      </div>

      {loadingDetails ? (
        <div className="panel details-loading">
          <div className="loading-spinner" />
          <p>Loading employee information...</p>
        </div>
      ) : error ? (
        <div className="panel">
          <ErrorMessage
            message={error}
            onRetry={() => setReloadKey((previous) => previous + 1)}
          />
        </div>
      ) : employee ? (
        <>
          <div className="panel employee-profile-panel">
            <div className="employee-profile-heading">
              <div className="employee-profile-avatar">
                {employee.employee_name
                  ?.split(' ')
                  .map((part) => part[0])
                  .slice(0, 2)
                  .join('')
                  .toUpperCase()}
              </div>

              <div className="employee-profile-name">
                <h2>{employee.employee_name}</h2>
                <p>{employee.job_role}</p>
                <span>{employee.employee_id}</span>
              </div>

              <StatusBadge status={employee.onboarding_status} />
            </div>

            <div className="employee-information-grid">
              <div>
                <span>Email address</span>
                <strong>{employee.email || 'Not available'}</strong>
              </div>

              <div>
                <span>Joining date</span>
                <strong>{employee.start_date || 'Not available'}</strong>
              </div>

              <div>
                <span>Employee ID</span>
                <strong>{employee.employee_id}</strong>
              </div>

              <div>
                <span>Job role</span>
                <strong>{employee.job_role}</strong>
              </div>
            </div>
          </div>

          <div className="details-section-heading">
            <h2>Onboarding Progress</h2>
            <span>{progress}% completed</span>
          </div>

          <div className="details-stats-grid">
            <StatCard
              icon={CheckCircle2}
              label="Completed"
              value={completedTasks}
              color="green"
              description="Tasks completed"
            />
            <StatCard
              icon={Activity}
              label="In Progress"
              value={inProgressTasks}
              color="blue"
              description="Tasks underway"
            />
            <StatCard
              icon={CircleAlert}
              label="Pending"
              value={pendingTasks}
              color="orange"
              description="Tasks remaining"
            />
          </div>

          <div className="panel details-section">
            <div className="details-section-heading">
              <h3>Onboarding Checklist</h3>
              <span>{completedTasks} of {tasks.length} completed</span>
            </div>

            <div className="details-progress-track">
              <div
                className="details-progress-fill"
                style={{ width: `${progress}%` }}
              />
            </div>

            {tasks.length === 0 ? (
              <p className="details-empty-text">
                No onboarding tasks found.
              </p>
            ) : (
              <div className="details-task-list">
                {tasks.map((task) => (
                  <div className="details-task-row" key={task.task_id}>
                    <div className="details-task-info">
                      <strong>{task.task_name}</strong>
                      <span>{task.task_id}</span>
                    </div>
                    <StatusBadge status={task.status} />
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="details-two-column">
            <div className="panel details-section">
              <div className="details-card-heading">
                <Mail size={20} />
                <h3>Welcome Email</h3>
              </div>

              {emailDraft ? (
                <>
                  <div className="details-email-meta">
                    <span>Draft ID</span>
                    <strong>{emailDraft.draft_id}</strong>
                    <span>Recipient</span>
                    <strong>{emailDraft.recipient}</strong>
                    <span>Review status</span>
                    <StatusBadge status={emailDraft.status} />
                  </div>

                  <div className="details-email-preview">
                    <strong>{emailDraft.subject}</strong>
                    <p>{emailDraft.body}</p>
                  </div>
                </>
              ) : (
                <p className="details-empty-text">
                  No welcome email draft is available.
                </p>
              )}
            </div>

            <div className="panel details-section">
              <div className="details-card-heading">
                <Monitor size={20} />
                <h3>IT Access Requests</h3>
              </div>

              {itRequests.length === 0 ? (
                <p className="details-empty-text">
                  No IT access requests found.
                </p>
              ) : (
                <div className="details-it-list">
                  {itRequests.map((request) => (
                    <div
                      className="details-it-row"
                      key={request.request_id}
                    >
                      <div>
                        <strong>{request.resource}</strong>
                        <span>{request.request_id}</span>
                        <small>
                          Provisioning: {request.provisioning_status?.replaceAll('_', ' ')}
                        </small>
                      </div>

                      <StatusBadge status={request.status} />

                      {request.approved_by && (
                        <p className="details-approval-comment">
                          Approved by: {request.approved_by}
                          {request.review_comment
                            ? ` — ${request.review_comment}`
                            : ''}
                        </p>
                      )}
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </>
      ) : (
        <div className="panel details-empty">
          <p>Employee information is unavailable.</p>
        </div>
      )}
    </div>
  )
}

function HRApprovalsPage({ employees }) {
  const [requests, setRequests] = useState([])
  const [comments, setComments] = useState({})
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')
  const [busyRequestId, setBusyRequestId] = useState('')
  const [reloadKey, setReloadKey] = useState(0)
  const [historyByRequest, setHistoryByRequest] = useState({})
  const [expandedHistoryId, setExpandedHistoryId] = useState('')

  useEffect(() => {
    let cancelled = false

    async function loadRequests() {
      setLoading(true)
      setError('')

      try {
        const results = await Promise.allSettled(
          employees.map(async (employee) => {
            const result = await api.getITAccessRequests(employee.employee_id)

            return (result.requests || []).map((request) => ({
              ...request,
              employee_name:
                request.employee_name || employee.employee_name,
              employee_email: employee.email,
            }))
          })
        )

        const successfulResults = results
          .filter((result) => result.status === 'fulfilled')
          .flatMap((result) => result.value)

        if (results.length > 0 && successfulResults.length === 0 &&
          results.every((result) => result.status === 'rejected')) {
          throw new Error('Could not load IT access requests.')
        }

        if (!cancelled) {
          setRequests(successfulResults)
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || 'Failed to load approval requests.')
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    if (employees.length > 0) {
      loadRequests()
    } else {
      setRequests([])
      setLoading(false)
    }

    return () => {
      cancelled = true
    }
  }, [employees, reloadKey])

  async function handleReview(requestId, decision) {
    const comment = comments[requestId]?.trim() || ''

    if (comment.length < 5) {
      setError('Please enter a review comment of at least 5 characters.')
      return
    }

    setBusyRequestId(requestId)
    setError('')
    setNotice('')

    try {
      await api.reviewITAccessRequest(
        requestId,
        decision,
        'HR-ADMIN-001',
        comment
      )

      setNotice(`Request ${requestId} was ${decision} successfully.`)

      setComments((previous) => ({
        ...previous,
        [requestId]: '',
      }))

      setReloadKey((previous) => previous + 1)
    } catch (err) {
      setError(err.message || 'Unable to review this request.')
    } finally {
      setBusyRequestId('')
    }
  }

  async function toggleHistory(requestId) {
    if (expandedHistoryId === requestId) {
      setExpandedHistoryId('')
      return
    }

    setExpandedHistoryId(requestId)

    if (historyByRequest[requestId]) {
      return
    }

    try {
      const result = await api.getApprovalHistory(requestId)

      setHistoryByRequest((previous) => ({
        ...previous,
        [requestId]: result.history || [],
      }))
    } catch {
      setHistoryByRequest((previous) => ({
        ...previous,
        [requestId]: [],
      }))
    }
  }

  const pendingRequests = requests.filter(
    (request) => request.status === 'pending_approval'
  )

  const reviewedRequests = requests.filter(
    (request) => request.status !== 'pending_approval'
  )

  if (loading) {
    return (
      <div className="details-loading">
        Loading HR approval requests...
      </div>
    )
  }

  return (
    <section className="approvals-page">
      <div className="approvals-page-heading">
        <div>
          <h2>HR Approval Management</h2>
          <p>Review and manage employee IT access requests.</p>
        </div>

        <button
          className="secondary-button"
          onClick={() => setReloadKey((previous) => previous + 1)}
        >
          Refresh
        </button>
      </div>

      <div className="approval-summary">
        <div className="approval-summary-card">
          <span>Pending approvals</span>
          <strong>{pendingRequests.length}</strong>
        </div>

        <div className="approval-summary-card">
          <span>Reviewed requests</span>
          <strong>{reviewedRequests.length}</strong>
        </div>

        <div className="approval-summary-card">
          <span>Total requests</span>
          <strong>{requests.length}</strong>
        </div>
      </div>

      {error && (
        <div className="approval-message error-message">{error}</div>
      )}

      {notice && (
        <div className="approval-message success-message">{notice}</div>
      )}

      <div className="approval-demo-notice">
        Demo approver: <strong>HR-ADMIN-001</strong>. This is a demonstration
        allowlist, not production authentication.
      </div>

      <div className="approval-section">
        <h3>Pending IT Access Requests</h3>

        {pendingRequests.length === 0 ? (
          <div className="details-empty">
            No pending IT access requests.
          </div>
        ) : (
          <div className="approval-request-list">
            {pendingRequests.map((request) => (
              <article className="approval-request-card" key={request.request_id}>
                <div className="approval-request-header">
                  <div>
                    <h4>{request.resource || 'IT Access Request'}</h4>
                    <p>{request.employee_name}</p>
                    <span>{request.employee_email}</span>
                  </div>

                  <StatusBadge status={request.status} />
                </div>

                <div className="approval-request-meta">
                  <span>
                    Request ID: <strong>{request.request_id}</strong>
                  </span>
                  <span>
                    Employee ID: <strong>{request.employee_id}</strong>
                  </span>
                  <span>
                    Provisioning:{' '}
                    <strong>{request.provisioning_status || 'not_started'}</strong>
                  </span>
                </div>

                <label className="approval-comment-label">
                  HR review comment
                </label>

                <textarea
                  className="approval-comment-input"
                  rows={3}
                  placeholder="Enter your reason for approving or rejecting this request..."
                  value={comments[request.request_id] || ''}
                  onChange={(event) =>
                    setComments((previous) => ({
                      ...previous,
                      [request.request_id]: event.target.value,
                    }))
                  }
                />

                <div className="approval-action-row">
                  <button
                    className="approve-button"
                    disabled={busyRequestId === request.request_id}
                    onClick={() => handleReview(request.request_id, 'approved')}
                  >
                    {busyRequestId === request.request_id
                      ? 'Processing...'
                      : 'Approve'}
                  </button>

                  <button
                    className="reject-button"
                    disabled={busyRequestId === request.request_id}
                    onClick={() => handleReview(request.request_id, 'rejected')}
                  >
                    Reject
                  </button>
                </div>
              </article>
            ))}
          </div>
        )}
      </div>

      <div className="approval-section">
        <h3>Reviewed Requests</h3>

        {reviewedRequests.length === 0 ? (
          <div className="details-empty">
            No requests have been reviewed yet.
          </div>
        ) : (
          <div className="approval-reviewed-list">
            {reviewedRequests.map((request) => (
              <article className="approval-reviewed-card" key={request.request_id}>
                <div>
                  <strong>{request.resource || 'IT Access Request'}</strong>
                  <p>{request.employee_name} · {request.request_id}</p>
                </div>

                <StatusBadge status={request.status} />

                <p className="approval-provisioning-note">
                  Provisioning status: {request.provisioning_status || 'not_started'}
                </p>

                <button
                  className="history-button"
                  onClick={() => toggleHistory(request.request_id)}
                >
                  {expandedHistoryId === request.request_id
                    ? 'Hide approval history'
                    : 'View approval history'}
                </button>

                {expandedHistoryId === request.request_id && (
                  <div className="approval-history">
                    {(historyByRequest[request.request_id] || []).length === 0 ? (
                      <p>No approval history available.</p>
                    ) : (
                      historyByRequest[request.request_id].map((record, index) => (
                        <div key={`${request.request_id}-${index}`}>
                          <strong>
                            {record.decision} by {record.approver_id}
                          </strong>
                          <p>{record.comment}</p>
                          <span>{record.reviewed_at}</span>
                        </div>
                      ))
                    )}
                  </div>
                )}
              </article>
            ))}
          </div>
        )}
      </div>
    </section>
  )
}

function StatCard({ icon: Icon, label, value, color, description }) {
  return (
    <div className="stat-card">
      <div className={`stat-icon ${color}`}>
        <Icon size={21} />
      </div>

      <p>{label}</p>
      <h3>{value}</h3>
      <span>{description}</span>
    </div>
  )
}

function EmployeeRow({ employee }) {
  return (
    <div className="employee-row">
      <div className="person-avatar">
        {employee.employee_name
          ?.split(' ')
          .map((part) => part[0])
          .slice(0, 2)
          .join('')
          .toUpperCase()}
      </div>

      <div className="employee-row-info">
        <strong>{employee.employee_name}</strong>
        <span>{employee.job_role}</span>
      </div>

      <StatusBadge status={employee.onboarding_status} />
    </div>
  )
}

function StatusBadge({ status }) {
  const normalized = status?.toLowerCase() || 'unknown'
  const label = normalized.replaceAll('_', ' ')
  const statusClass = normalized.replaceAll('_', '-')

  return (
    <span className={`status-badge ${statusClass}`}>
      {label}
    </span>
  )
}

function ErrorMessage({ message, onRetry }) {
  return (
    <div className="error-message">
      <CircleAlert size={18} />
      <span>{message}</span>

      <button onClick={onRetry}>
        Retry
      </button>
    </div>
  )
}

export default App
