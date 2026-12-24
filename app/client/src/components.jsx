import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { Icon } from './ui.jsx';

export const Logo = ({ size = 52 }) => <img src="/logo.png" alt="COMSATS University Islamabad logo" width={size} height={size * 229 / 219} className="logo-img" />;

export function Layout({ user, onLogout, children }) {
  const nav = useNavigate();
  const links = user.role === 'admin'
    ? [['/admin', 'Dashboard', 'chart'], ['/admin/complaints', 'Manage Complaints', 'list']]
    : [['/student', 'Home', 'home'], ['/student/new', 'Submit Complaint', 'plus'], ['/student/complaints', 'My Complaints', 'list']];
  return (
    <div className="site">
      <div className="topbar">
        <span><Icon n="pin" s={14} /> COMSATS Road, Off G.T. Road, Sahiwal</span>
        <span><Icon n="phone" s={14} /> 040-4305001-7</span>
        <span className="sp" />
        <span>sahiwal.comsats.edu.pk</span>
      </div>
      <header className="header">
        <div className="brand"><Logo size={50} />
          <div><b>COMSATS University Islamabad</b><small>Sahiwal Campus · Complaint &amp; Maintenance Portal</small></div></div>
        <nav>{links.map(([to, label, ic]) => <NavLink key={to} to={to} end><Icon n={ic} s={16} />{label}</NavLink>)}</nav>
        <div className="user">
          <div className="avatar">{user.full_name.split(' ').map((w) => w[0]).slice(0, 2).join('')}</div>
          <div className="uinfo"><b>{user.full_name}</b><small>{user.role === 'admin' ? 'Administrator' : user.reg_no}</small></div>
          <button className="icon-btn" title="Sign out" onClick={() => { onLogout(); nav('/'); }}><Icon n="logout" /></button>
        </div>
      </header>
      <main className="content">{children}</main>
      <footer className="footer">
        <div><b>COMSATS University Islamabad, Sahiwal Campus</b><br />Campus Complaint &amp; Maintenance Management System</div>
        <div className="r">CSE-494 Software Project Management · Final-term Fall-2026<br />Built with React · Node.js · MongoDB</div>
      </footer>
    </div>
  );
}
