import React, { useState } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { getSession, setSession } from './api.js';
import { Layout } from './components.jsx';
import { ToastProvider } from './ui.jsx';
import Auth from './pages/Auth.jsx';
import { StudentHome, SubmitComplaint, MyComplaints } from './pages/Student.jsx';
import { AdminSummary, AdminComplaints } from './pages/Admin.jsx';

export default function App() {
  const [session, setS] = useState(getSession());
  const login = (s) => { setSession(s); setS(s); };
  const logout = () => { setSession(null); setS(null); };
  if (!session) return <ToastProvider><Auth onLogin={login} /></ToastProvider>;
  const { user } = session;
  const home = user.role === 'admin' ? '/admin' : '/student';
  return (
    <ToastProvider>
      <Layout user={user} onLogout={logout}>
        <Routes>
          {user.role === 'student' && <>
            <Route path="/student" element={<StudentHome user={user} />} />
            <Route path="/student/new" element={<SubmitComplaint />} />
            <Route path="/student/complaints" element={<MyComplaints />} />
          </>}
          {user.role === 'admin' && <>
            <Route path="/admin" element={<AdminSummary />} />
            <Route path="/admin/complaints" element={<AdminComplaints />} />
          </>}
          <Route path="*" element={<Navigate to={home} replace />} />
        </Routes>
      </Layout>
    </ToastProvider>
  );
}
