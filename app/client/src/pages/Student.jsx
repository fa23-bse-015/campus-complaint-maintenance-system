import React, { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { api } from '../api.js';
import { StatusBadge, PriorityTag, Modal, Timeline, Stat, Empty, PageHead, Pager, Icon, STATUS_CLASS, fmt, useToast } from '../ui.jsx';

function Table({ rows, onOpen }) {
  return (
    <div className="table-wrap"><table>
      <thead><tr><th>#</th><th>Complaint</th><th>Category</th><th>Priority</th><th>Status</th><th>Submitted</th></tr></thead>
      <tbody>{rows.map((c) => (
        <tr key={c.id} className="click" onClick={() => onOpen?.(c.id)}>
          <td className="id">#{c.id}</td>
          <td><b>{c.title}</b><small className="sub">{c.location}</small></td>
          <td>{c.category}</td><td><PriorityTag p={c.priority} /></td>
          <td><StatusBadge status={c.status} /></td><td className="nw">{fmt(c.created_at)}</td></tr>))}
      </tbody>
    </table></div>
  );
}

export function StudentHome({ user }) {
  const [list, setList] = useState(null);
  const nav = useNavigate();
  useEffect(() => { api('/complaints/mine').then(setList); }, []);
  if (!list) return <p className="muted">Loading…</p>;
  const n = (s) => list.filter((c) => c.status === s).length;
  return (<>
    <section className="hero">
      <div><span className="chip">Student portal</span><h2>Welcome, {user.full_name.split(' ')[0]}!</h2>
        <p>Facing a problem on campus? Submit a complaint and we will keep you updated at every step.</p></div>
      <Link className="btn light" to="/student/new"><Icon n="plus" s={18} /> New complaint</Link>
    </section>
    <div className="stats">
      <Stat icon="file" label="Total submitted" value={list.length} />
      <Stat icon="clock" label="Pending" value={n('Pending')} tone="amber" />
      <Stat icon="tool" label="In progress" value={n('In Progress')} tone="blue" />
      <Stat icon="check" label="Resolved" value={n('Resolved')} tone="green" />
    </div>
    <div className="card"><div className="card-head"><h3>Recent complaints</h3><Link to="/student/complaints" className="link">View all →</Link></div>
      {list.length ? <Table rows={list.slice(0, 4)} onOpen={() => nav('/student/complaints')} />
        : <Empty title="No complaints yet" text="When you submit a complaint it will appear here."><Link className="btn" to="/student/new">Submit your first complaint</Link></Empty>}
    </div>
  </>);
}

export function SubmitComplaint() {
  const nav = useNavigate(); const toast = useToast();
  const [cats, setCats] = useState([]);
  const [f, setF] = useState({ category_id: '', title: '', description: '', location: '', priority: 'Medium' });
  const [err, setErr] = useState('');
  useEffect(() => { api('/categories').then(setCats); }, []);
  const set = (k) => (e) => setF({ ...f, [k]: e.target.value });
  async function submit(e) {
    e.preventDefault(); setErr('');
    try { await api('/complaints', { method: 'POST', body: f }); toast('Complaint submitted successfully'); nav('/student/complaints'); }
    catch (x) { setErr(x.message); }
  }
  return (<>
    <PageHead title="Submit a complaint" sub="Tell us what is wrong and where. Clear details help us fix it faster." />
    <div className="two-col">
      <form className="card form" onSubmit={submit}>
        <div className="grid2">
          <label>Facility category
            <select value={f.category_id} onChange={set('category_id')}><option value="">Select category…</option>{cats.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}</select></label>
          <label>Priority
            <div className="seg">{['Low', 'Medium', 'High'].map((p) => <button type="button" key={p} className={f.priority === p ? `on ${p.toLowerCase()}` : ''} onClick={() => setF({ ...f, priority: p })}>{p}</button>)}</div></label>
        </div>
        <label>Complaint title<input value={f.title} onChange={set('title')} placeholder="Short summary, e.g. Projector not working" maxLength={150} /></label>
        <label>Location<input value={f.location} onChange={set('location')} placeholder="e.g. Block C, Room C-12" maxLength={120} /></label>
        <label>Description<textarea rows="5" value={f.description} onChange={set('description')} placeholder="Describe the problem in detail" /><small className="count">{f.description.length} characters</small></label>
        {err && <div className="error"><Icon n="alert" s={16} /> {err}</div>}
        <button className="btn" type="submit"><Icon n="check" s={17} /> Submit complaint</button>
      </form>
      <aside className="card tips"><h3>Tips for a quick fix</h3>
        <ul><li>Mention the exact room, lab or block.</li><li>Describe what happens and since when.</li><li>Use <b>High</b> only for safety or exam-critical issues.</li><li>You can follow progress under <b>My Complaints</b>.</li></ul></aside>
    </div>
  </>);
}

const PER = 6;
export function MyComplaints() {
  const [list, setList] = useState(null);
  const [open, setOpen] = useState(null);
  const [tab, setTab] = useState('All'); const [q, setQ] = useState(''); const [page, setPage] = useState(1);
  useEffect(() => { api('/complaints/mine').then(setList); }, []);
  const rows = useMemo(() => (list || []).filter((c) => (tab === 'All' || c.status === tab) && (c.title + c.location).toLowerCase().includes(q.toLowerCase())), [list, tab, q]);
  useEffect(() => setPage(1), [tab, q]);
  if (!list) return <p className="muted">Loading…</p>;
  const count = (s) => (s === 'All' ? list.length : list.filter((c) => c.status === s).length);
  return (<>
    <PageHead title="My complaints" sub="Click a complaint to see its full status history." />
    <div className="card">
      <div className="toolbar">
        <div className="chips">{['All', ...Object.keys(STATUS_CLASS)].map((t) => <button key={t} className={tab === t ? 'on' : ''} onClick={() => setTab(t)}>{t} <em>{count(t)}</em></button>)}</div>
        <div className="search"><Icon n="search" s={16} /><input placeholder="Search my complaints…" value={q} onChange={(e) => setQ(e.target.value)} /></div>
      </div>
      {rows.length ? <><Table rows={rows.slice((page - 1) * PER, page * PER)} onOpen={(id) => api(`/complaints/${id}`).then(setOpen)} />
        <Pager page={page} pages={Math.ceil(rows.length / PER)} onPage={setPage} /></>
        : <Empty icon="search" title="Nothing found" text="No complaints match your filter." />}
    </div>
    {open && <Modal title={`Complaint #${open.id}`} onClose={() => setOpen(null)}>
      <h4 className="m-title">{open.title}</h4>
      <div className="meta"><span><Icon n="tool" s={14} /> {open.category}</span><span><Icon n="pin" s={14} /> {open.location}</span><PriorityTag p={open.priority} /><StatusBadge status={open.status} /></div>
      <p className="desc">{open.description}</p><h4>Status history</h4><Timeline history={open.history} />
    </Modal>}
  </>);
}
