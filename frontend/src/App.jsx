
import { useEffect, useState } from 'react'
import {
  Activity,
  Bot,
  BriefcaseBusiness,
  CalendarDays,
  CheckCircle2,
  ChevronRight,
  CircleAlert,
  LayoutDashboard,
  Menu,
  Search,
  Users,
  UserPlus,
  X,
} from 'lucide-react'
import { api } from './services/api'
import './App.css'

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

  // Initial employee loading without synchronous state updates in the effect.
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
          ) : (
            <EmployeesPage
              employees={filteredEmployees}
              loading={loading}
              error={error}
              search={search}
              setSearch={setSearch}
              onRetry={() => loadEmployees(true)}
            />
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

  // Use a stable CSS class while preserving the readable status label.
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
