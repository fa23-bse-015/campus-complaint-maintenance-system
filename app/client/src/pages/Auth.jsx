import React, { useState } from 'react';
import { api } from '../api.js';
import { Logo } from '../components.jsx';
import { Icon } from '../ui.jsx';

export default function Auth({ onLogin }) {
  const [mode, setMode] = useState('login');
  const [f, setF] = useState({ full_name: '', reg_no: '', email: '', password: '' });
  const [err, setErr] = useState('');
  const [show, setShow] = useState(false);
  const set = (k) => (e) => setF({ ...f, [k]: e.target.value });
  const fill = (email, password) => setF({ ...f, email, password });

  async function submit(e) {
    e.preventDefault(); setErr('');
    try {
      const data = await api(`/auth/${mode}`, { method: 'POST', body: f });
      onLogin(data);
      window.history.replaceState({}, '', data.user.role === 'admin' ? '/admin' : '/student');
    } catch (x) { setErr(x.message); }
  }
  const Field = ({ icon, children }) => <div className="field"><Icon n={icon} s={17} />{children}</div>;
  return (
    <div className="auth">
      <section className="auth-hero">
        <div className="auth-top"><Logo size={78} /><div><b>COMSATS University Islamabad</b><span>Sahiwal Campus</span></div></div>
        <h1>Campus Complaint &amp;<br />Maintenance Portal</h1>
        <p>Report problems with classrooms, laboratories, furniture, electricity or internet — and follow every complaint until it is resolved.</p>
        <ul className="hero-points">
          <li><Icon n="plus" s={18} /><span><b>Report in a minute</b>Choose a category, describe the issue, set a priority.</span></li>
          <li><Icon n="clock" s={18} /><span><b>Track every step</b>See Pending, In Progress, Resolved or Rejected with remarks.</span></li>
          <li><Icon n="chart" s={18} /><span><b>Clear reporting</b>Administrators get a live summary of all complaints.</span></li>
        </ul>
      </section>
      <section className="auth-panel">
        <form className="auth-card" onSubmit={submit}>
          <h2>{mode === 'login' ? 'Welcome back' : 'Create student account'}</h2>
          <p className="muted">{mode === 'login' ? 'Sign in to continue to your portal.' : 'Register with your university details.'}</p>
          <div className="tabs">
            <button type="button" className={mode === 'login' ? 'on' : ''} onClick={() => { setMode('login'); setErr(''); }}>Sign in</button>
            <button type="button" className={mode === 'register' ? 'on' : ''} onClick={() => { setMode('register'); setErr(''); }}>Student sign-up</button>
          </div>
          {mode === 'register' && <>
            <label>Full name<Field icon="user"><input value={f.full_name} onChange={set('full_name')} placeholder="e.g. Amna Khan" /></Field></label>
            <label>Registration no.<Field icon="id"><input value={f.reg_no} onChange={set('reg_no')} placeholder="FA23-BSE-015" /></Field></label>
          </>}
          <label>Email<Field icon="mail"><input type="email" value={f.email} onChange={set('email')} placeholder="you@cui.edu.pk" /></Field></label>
          <label>Password<Field icon="lock"><input type={show ? 'text' : 'password'} value={f.password} onChange={set('password')} placeholder="Minimum 6 characters" />
            <button type="button" className="eye" onClick={() => setShow(!show)} aria-label="Show password"><Icon n="eye" s={17} /></button></Field></label>
          {err && <div className="error"><Icon n="alert" s={16} /> {err}</div>}
          <button className="btn block" type="submit">{mode === 'login' ? 'Sign in' : 'Create account'}</button>
          {mode === 'login' && <div className="demo"><small>Quick demo login</small>
            <div><button type="button" onClick={() => fill('student@cui.edu.pk', 'Student@123')}>Student</button>
              <button type="button" onClick={() => fill('admin@cui.edu.pk', 'Admin@123')}>Administrator</button></div></div>}
        </form>
      </section>
    </div>
  );
}
