const jwt = require('jsonwebtoken');
const SECRET = process.env.JWT_SECRET || 'ccms-local-secret-change-me';

const sign = (user) => jwt.sign({ id: user.id, role: user.role }, SECRET, { expiresIn: '8h' });

function requireAuth(req, res, next) {
  const h = req.headers.authorization || '';
  const token = h.startsWith('Bearer ') ? h.slice(7) : null;
  if (!token) return res.status(401).json({ error: 'Authentication required' });
  try {
    req.user = jwt.verify(token, SECRET);
    next();
  } catch {
    res.status(401).json({ error: 'Invalid or expired session' });
  }
}

const requireRole = (role) => (req, res, next) =>
  req.user && req.user.role === role ? next() : res.status(403).json({ error: 'Access denied for your role' });

module.exports = { sign, requireAuth, requireRole };
