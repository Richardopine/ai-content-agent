import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom'
import ExtractStylePage from './pages/ExtractStylePage'
import ConvertPage from './pages/ConvertPage'
import './App.css'

function Navigation() {
  const location = useLocation()

  return (
    <nav className="main-nav">
      <div className="nav-container">
        <Link to="/" className="nav-logo">文风转换</Link>
        <div className="nav-links">
          <Link 
            to="/extract-style" 
            className={location.pathname === '/extract-style' ? 'nav-link active' : 'nav-link'}
          >
            上传风格
          </Link>
          <Link 
            to="/convert" 
            className={location.pathname === '/convert' ? 'nav-link active' : 'nav-link'}
          >
            文风转写
          </Link>
        </div>
      </div>
    </nav>
  )
}

function App() {
  return (
    <Router>
      <div className="app">
        <Navigation />
        <Routes>
          <Route path="/" element={<ConvertPage />} />
          <Route path="/extract-style" element={<ExtractStylePage />} />
          <Route path="/convert" element={<ConvertPage />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App
