import React, { useEffect, useMemo, useState } from 'react';
import { api } from '../api.js';
import { StatusBadge, PriorityTag, Modal, Timeline, Bars, Donut, Stat, Empty, PageHead, Pager, Icon, STATUS_CLASS, STATUS_COLOR, fmt, useToast } from '../ui.jsx';

const PRIO_COLOR = { High: '#C8372D', Medium: '#E59A12', Low: '#1C9A5B' };

export function AdminSummary() {
  const [s, setS] = useState(null); const [recent, setRecent] = useState([]);
  const toast = useToast();
  useEffect(() => { api('/admin/summary').then(setS); api('/admin/complaints').then((r) => setRecent(r.slice(0, 5))); }, []);
  async function exportCsv() {
    const res = await api('/admin/summary.csv', { raw: true });
    const url = URL.createObjectURL(await res.blob());
    Object.assign(document.createElement('a'), { href: url, download: 'complaint-summary.csv' }).click();
    toast('Summary exported as CSV');
  }
  if (!s) return <p className="muted">Loading…</p>;
  const cnt = (l) => s.byStatus.find((x) => x.label === l).count;
  return (<>
    <PageHead title="Complaint summary" sub={`Generated ${new Date(s.generatedAt).toLocaleString()}`}>
      <button className="btn ghost" onClick={() => window.print()}><Icon n="print" s={16} /> Print</button>
      <button className="btn" onClick={exportCsv}><Icon n="download" s={16} /> Export CSV</button>
    </PageHead>
    <div className="stats">
      <Stat icon="file" label="Total complaints" value={s.total} />
      <Stat icon="clock" label="Pending" value={cnt('Pending')} tone="amber" />
      <Stat icon="tool" label="In progress" value={cnt('In Progress')} tone="blue" />
      <Stat icon="check" label="Resolved" value={cnt('Resolved')} tone="green" />
      <Stat icon="x" label="Rejected" value={cnt('Rejected')} tone="red" />
    </div>
    <div className="grid3">
      <div className="card"><h3>Status overview</h3><Donut rows={s.byStatus} total={s.total} /></div>
      <div className="card"><h3>By category</h3><Bars rows={s.byCategory} total={Math.max(1, ...s.byCategory.map((r) => r.count))} /></div>
      <div className="card"><h3>By priority</h3><Bars rows={s.byPriority} total={Math.max(1, ...s.byPriority.map((r) => r.count))} color={(l) => PRIO_COLOR[l]} />
        <div className="rate"><b>{s.resolutionRate}%</b><small>resolution rate</small></div></div>
    </div>
    <div className="card"><div className="card-head"><h3>Latest complaints</h3></div>
      <div className="table-wrap"><table><thead><tr><th>#</th><th>Complaint</th><th>Student</th><th>Priority</th><th>Status</th></tr></thead>
        <tbody>{recent.map((c) => <tr key={c.id}><td className="id">#{c.id}</td><td><b>{c.title}</b><small className="sub">{c.category} · {c.location}</small></td><td>{c.student_name}</td><td><PriorityTag p={c.priority} /></td><td><StatusBadge status={c.status} /></td></tr>)}</tbody></table></div>
    </div>
  </>);
}

const PER = 8;
export function AdminComplaints() {
  const toast = useToast();
  const [rows, setRows] = useState([]); const [cats, setCats] = useState([]);
  const [flt, setFlt] = useState({ q: '', status: '', category_id: '', priority: '' });
  const [sel, setSel] = useState(null); const [upd, setUpd] = useState({ status: '', remarks: '' });
  const [err, setErr] = useState(''); const [page, setPage] = useState(1); const [sort, setSort] = useState({ k: 'id', d: -1 });
  const load = () => api('/admin/complaints?' + new URLSearchParams(Object.entries(flt).filter(([, v]) => v))).then(setRows);
  useEffect(() => { api('/categories').then(setCats); }, []);
  useEffect(() => { load(); setPage(1); }, [flt]);
  const set = (k) => (e) => setFlt({ ...flt, [k]: e.target.value });
  const sorted = useMemo(() => [...rows].sort((a, b) => (a[sort.k] > b[sort.k] ? 1 : -1) * sort.d), [rows, sort]);
  const th = (k, label) => <th className="sortable" onClick={() => setSort({ k, d: sort.k === k ? -sort.d : 1 })}>{label}{sort.k === k ? (sort.d > 0 ? ' ▲' : ' ▼') : ''}</th>;

  async function open(id) { const c = await api(`/complaints/${id}`); setSel(c); setUpd({ status: c.status, remarks: '' }); setErr(''); }
  async function save() {
    try { await api(`/admin/complaints/${sel.id}/status`, { method: 'PATCH', body: upd }); toast(`Complaint #${sel.id} updated to ${upd.status}`); await open(sel.id); load(); }
    catch (x) { setErr(x.message); }
  }
  return (<>
    <PageHead title="Manage complaints" sub={`${rows.length} complaint${rows.length === 1 ? '' : 's'} found`} />
    <div className="card">
      <div className="filters">
        <div className="search wide"><Icon n="search" s={16} /><input placeholder="Search title, location or student…" value={flt.q} onChange={set('q')} /></div>
        <select value={flt.status} onChange={set('status')}><option value="">All statuses</option>{Object.keys(STATUS_CLASS).map((s) => <option key={s}>{s}</option>)}</select>
        <select value={flt.category_id} onChange={set('category_id')}><option value="">All categories</option>{cats.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}</select>
        <select value={flt.priority} onChange={set('priority')}><option value="">All priorities</option><option>High</option><option>Medium</option><option>Low</option></select>
      </div>
      {rows.length ? <>
        <div className="table-wrap"><table>
          <thead><tr>{th('id', '#')}{th('title', 'Complaint')}{th('student_name', 'Student')}{th('category', 'Category')}{th('priority', 'Priority')}{th('status', 'Status')}{th('created_at', 'Submitted')}</tr></thead>
          <tbody>{sorted.slice((page - 1) * PER, page * PER).map((c) => (
            <tr key={c.id} className="click" onClick={() => open(c.id)}>
              <td className="id">#{c.id}</td><td><b>{c.title}</b><small className="sub">{c.location}</small></td><td>{c.student_name}</td><td>{c.category}</td>
              <td><PriorityTag p={c.priority} /></td><td><StatusBadge status={c.status} /></td><td className="nw">{fmt(c.created_at)}</td></tr>))}
          </tbody></table></div>
        <Pager page={page} pages={Math.ceil(rows.length / PER)} onPage={setPage} /></>
        : <Empty icon="search" title="No complaints match" text="Try changing or clearing the filters." />}
    </div>
    {sel && <Modal title={`Complaint #${sel.id}`} onClose={() => setSel(null)}>
      <h4 className="m-title">{sel.title}</h4>
      <div className="meta"><span><Icon n="user" s={14} /> {sel.student_name} ({sel.student_reg_no})</span><span><Icon n="tool" s={14} /> {sel.category}</span><span><Icon n="pin" s={14} /> {sel.location}</span><PriorityTag p={sel.priority} /></div>
      <p className="desc">{sel.description}</p>
      <div className="update"><h4>Update status</h4>
        <div className="seg wide">{Object.keys(STATUS_CLASS).map((s) => <button type="button" key={s} className={upd.status === s ? 'on' : ''} style={upd.status === s ? { background: STATUS_COLOR[s], borderColor: STATUS_COLOR[s] } : {}} onClick={() => setUpd({ ...upd, status: s })}>{s}</button>)}</div>
        <input placeholder="Remarks for the student (optional)" value={upd.remarks} onChange={(e) => setUpd({ ...upd, remarks: e.target.value })} />
        <button className="btn" onClick={save}><Icon n="check" s={16} /> Save update</button>
        {err && <div className="error"><Icon n="alert" s={16} /> {err}</div>}
      </div>
      <h4>Status history</h4><Timeline history={sel.history} />
    </Modal>}
  </>);
}
