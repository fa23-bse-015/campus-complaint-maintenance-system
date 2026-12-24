import React, { createContext, useContext, useState, useCallback } from 'react';

const P = {
  home: 'M3 11l9-8 9 8M5 10v10h5v-6h4v6h5V10',
  plus: 'M12 5v14M5 12h14',
  list: 'M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01',
  chart: 'M4 20V10M10 20V4M16 20v-7M22 20H2',
  logout: 'M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4M16 17l5-5-5-5M21 12H9',
  search: 'M11 19a8 8 0 100-16 8 8 0 000 16zM21 21l-4.3-4.3',
  clock: 'M12 22a10 10 0 100-20 10 10 0 000 20zM12 6v6l4 2',
  tool: 'M14.7 6.3a4 4 0 005 5L21 13l-8 8-5-5 8-8zM3 21l4-4',
  check: 'M20 6L9 17l-5-5',
  x: 'M18 6L6 18M6 6l12 12',
  download: 'M12 3v12M7 10l5 5 5-5M4 21h16',
  print: 'M6 9V3h12v6M6 18H4a2 2 0 01-2-2v-5a2 2 0 012-2h16a2 2 0 012 2v5a2 2 0 01-2 2h-2M6 14h12v7H6z',
  mail: 'M3 5h18v14H3zM3 7l9 6 9-6',
  lock: 'M5 11h14v10H5zM8 11V7a4 4 0 018 0v4',
  user: 'M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2M12 11a4 4 0 100-8 4 4 0 000 8z',
  id: 'M3 5h18v14H3zM8 11a2 2 0 100-4 2 2 0 000 4zM5 16c.5-2 5.5-2 6 0M14 9h4M14 13h4',
  pin: 'M12 22s8-7 8-13a8 8 0 10-16 0c0 6 8 13 8 13zM12 12a3 3 0 100-6 3 3 0 000 6z',
  alert: 'M12 9v4M12 17h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z',
  file: 'M14 3H6a2 2 0 00-2 2v14a2 2 0 002 2h12a2 2 0 002-2V9zM14 3v6h6M8 13h8M8 17h5',
  eye: 'M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12zM12 15a3 3 0 100-6 3 3 0 000 6z',
  phone: 'M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1 1 .4 1.9.7 2.8a2 2 0 01-.5 2.1L8 9.9a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.8.7a2 2 0 011.7 2z',
};
export const Icon = ({ n, s = 18, c = 'currentColor' }) => (
  <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={P[n]} /></svg>
);

/* ---------- toast notifications ---------- */
const ToastCtx = createContext(() => {});
export const useToast = () => useContext(ToastCtx);
export function ToastProvider({ children }) {
  const [list, setList] = useState([]);
  const push = useCallback((msg, type = 'ok') => {
    const id = Math.random();
    setList((l) => [...l, { id, msg, type }]);
    setTimeout(() => setList((l) => l.filter((t) => t.id !== id)), 3200);
  }, []);
  return (
    <ToastCtx.Provider value={push}>
      {children}
      <div className="toasts">{list.map((t) => <div key={t.id} className={`toast ${t.type}`}><Icon n={t.type === 'ok' ? 'check' : 'alert'} s={16} /> {t.msg}</div>)}</div>
    </ToastCtx.Provider>
  );
}

/* ---------- small building blocks ---------- */
export const STATUS_CLASS = { Pending: 'pending', 'In Progress': 'progress', Resolved: 'resolved', Rejected: 'rejected' };
export const STATUS_COLOR = { Pending: '#E59A12', 'In Progress': '#0A4DA2', Resolved: '#1C9A5B', Rejected: '#C8372D' };
export const StatusBadge = ({ status }) => <span className={`badge ${STATUS_CLASS[status]}`}><i />{status}</span>;
export const PriorityTag = ({ p }) => <span className={`prio ${p.toLowerCase()}`}>{p}</span>;
export const fmt = (d) => new Date(d.replace(' ', 'T')).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' });

export const Modal = ({ title, onClose, children }) => (
  <div className="overlay" onClick={onClose}>
    <div className="modal" onClick={(e) => e.stopPropagation()}>
      <div className="modal-head"><h3>{title}</h3><button className="x" onClick={onClose} aria-label="Close"><Icon n="x" /></button></div>
      {children}
    </div>
  </div>
);

export function Timeline({ history }) {
  return (
    <ol className="timeline">
      {history.map((h) => (
        <li key={h.id}>
          <div className="tl-top"><StatusBadge status={h.new_status} /><small>{fmt(h.changed_at)} · {h.changed_by_name}</small></div>
          {h.remarks && <p>{h.remarks}</p>}
        </li>
      ))}
    </ol>
  );
}

export const Stat = ({ icon, label, value, tone = 'blue' }) => (
  <div className={`stat ${tone}`}><div className="stat-ic"><Icon n={icon} s={22} /></div><div><small>{label}</small><b>{value}</b></div></div>
);

export const Bars = ({ rows, total, color }) => (
  <div className="bars">
    {rows.map((r) => (
      <div className="bar-row" key={r.label}>
        <span>{r.label}</span>
        <div className="track"><div className="fill" style={{ width: `${total ? (r.count / total) * 100 : 0}%`, background: color?.(r.label) }} /></div>
        <b>{r.count}</b>
      </div>
    ))}
  </div>
);

export function Donut({ rows, total }) {
  const R = 52, C = 2 * Math.PI * R; let off = 0;
  return (
    <div className="donut">
      <svg viewBox="0 0 140 140" width="170" height="170">
        <circle cx="70" cy="70" r={R} fill="none" stroke="#E6EEF8" strokeWidth="18" />
        {total > 0 && rows.map((r) => {
          const len = (r.count / total) * C; const el = (
            <circle key={r.label} cx="70" cy="70" r={R} fill="none" stroke={STATUS_COLOR[r.label]} strokeWidth="18"
              strokeDasharray={`${len} ${C - len}`} strokeDashoffset={-off} transform="rotate(-90 70 70)" />); off += len; return el;
        })}
        <text x="70" y="68" textAnchor="middle" fontSize="26" fontWeight="800" fill="#062B5F">{total}</text>
        <text x="70" y="86" textAnchor="middle" fontSize="10" fill="#6B7A90">complaints</text>
      </svg>
      <ul>{rows.map((r) => <li key={r.label}><i style={{ background: STATUS_COLOR[r.label] }} />{r.label}<b>{r.count}</b></li>)}</ul>
    </div>
  );
}

export function Pager({ page, pages, onPage }) {
  if (pages <= 1) return null;
  return (
    <div className="pager">
      <button disabled={page === 1} onClick={() => onPage(page - 1)}>‹ Prev</button>
      <span>Page {page} of {pages}</span>
      <button disabled={page === pages} onClick={() => onPage(page + 1)}>Next ›</button>
    </div>
  );
}

export const Empty = ({ icon = 'file', title, text, children }) => (
  <div className="empty"><div className="empty-ic"><Icon n={icon} s={30} /></div><h4>{title}</h4><p>{text}</p>{children}</div>
);

export const PageHead = ({ title, sub, children }) => (
  <div className="page-head"><div><h2>{title}</h2>{sub && <p>{sub}</p>}</div><div className="actions">{children}</div></div>
);
