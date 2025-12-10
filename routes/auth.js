const express = require("express");
const router = express.Router();

const USERNAME = "admin";
const PASSWORD = "1234"; // you can change this!

router.post("/login", (req, res) => {
    const { username, password } = req.body;

    if (username === USERNAME && password === PASSWORD) {
        req.session.loggedIn = true;
        return res.redirect("/index.html");
    }

    res.send("Invalid login details!");
});

module.exports = router;
fetch('http://127.0.0.1:8000/api/signup/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ username: 'user1', password: 'pass123' })
})
.then(r => r.json()).then(console.log);

fetch('http://127.0.0.1:8000/api/login/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  credentials: 'include',              // important: include cookies
  body: JSON.stringify({ username, password })
})
.then(r => r.json()).then(console.log);
