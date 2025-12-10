const express = require('express');
const ContactMessage = require('../models/ContactMessage');

const router = express.Router();

// POST /contact
router.post('/', async (req, res) => {
  try {
    const { name, email, message } = req.body;
    const newMessage = new ContactMessage({ name, email, message });
    await newMessage.save();
    res.json({ status: 'success', message: 'Message received!' });
  } catch (err) {
    res.status(500).json({ status: 'error', message: err.message });
  }
});
fetch('http://127.0.0.1:8000/api/contact/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ name: 'Sharan', email: 'sharan@example.com', message: 'Hello' })
})
.then(r => r.json()).then(console.log);

// GET /contact/testimonials
router.get('/testimonials', async (req, res) => {
  const messages = await ContactMessage.find().sort({ createdAt: -1 });
  res.json(messages);
});
module.exports = router;
fetch('http://127.0.0.1:8000/api/testimonials/')
  .then(res => res.json())
  .then(data => console.log(data));
