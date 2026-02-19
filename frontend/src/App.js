import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import SignIn from './components/SignIn';
import SignUp from './components/SignUp';
import Feedback from './components/Feedback';
import AdminLogin from './components/AdminLogin';
import AdminDashboard from './components/AdminDashboard';
import './App.css';

function App() {
  const [user, setUser] = useState(null);
  const [isAdmin, setIsAdmin] = useState(false);

  return (
    <Router>
      <div className="App">
        <header className="App-header">
          <h1>AI Screening Test Platform</h1>
        </header>
        <main>
          <Routes>
            <Route path="/" element={<Navigate to="/signin" />} />
            <Route path="/signin" element={<SignIn setUser={setUser} />} />
            <Route path="/signup" element={<SignUp />} />
            <Route 
              path="/feedback" 
              element={user ? <Feedback user={user} /> : <Navigate to="/signin" />} 
            />
            <Route path="/admin" element={<AdminLogin setIsAdmin={setIsAdmin} />} />
            <Route 
              path="/admin/dashboard" 
              element={isAdmin ? <AdminDashboard /> : <Navigate to="/admin" />} 
            />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;