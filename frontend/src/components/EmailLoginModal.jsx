import React, { useState } from "react";
import "./EmailLoginModal.css";

const API_BASE = import.meta.env.VITE_API_BASE_URL;

function EmailLoginModal({ show }) {

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [email, setEmail] = useState("");
  const [mode, setMode] = useState("logout");

  if (!show) return null;

  const handleRegisterSubmit = async () => {
    if (!username || !email || !password) return alert("請填寫所有欄位");
    const res = await fetch(`${API_BASE}/api/register`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username: username, email: email, password: password })
      }
    );
    const data = await res.json();

    if (data.success) {
      alert("註冊成功! 請使用 Email 登入。");
      setMode("logout");
      window.location.reload();
    } else {
      alert("註冊失敗，請稍後再試。");
    }
  };

  const handleLoginSubmit = async () => {
    if (!email) return alert("請輸入 Email");

    const res = await fetch(`${API_BASE}/api/login`, 
      {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ email: email })
      }
    );
    const data = await res.json();
    console.log(data);

    if (data.success && data.token) {
      let token = data.token;
      localStorage.setItem("authToken", token);
      setMode("login");
      alert("登入成功!");
      // window.location.reload();
    } else if (data.success && data.message === "Email not found.") {
      setMode("register");
    } else {
      alert("發生錯誤，請稍後再試。");
    }

  };

  switch (mode) {
    case "register":
      return (
        <div className="email-overlay">
          <div className="email-modal">
            <h3>Email 未註冊，請先註冊</h3>
            <input type="username" placeholder="請輸入使用者名稱" value={username} onChange={(e) => setUsername(e.target.value)}/>
            <input type="email" placeholder="example@gmail.com" value={email} onChange={(e) => setEmail(e.target.value)}/>
            <input type="password" placeholder="請輸入密碼" value={password} onChange={(e) => setPassword(e.target.value)}/>
            <div className="email-actions">
              <button onClick={handleRegisterSubmit}>註冊</button>
              <button className="cancel">取消</button>
            </div>
          </div>
        </div>
      );
    case "logout":
      return (
        <div className="email-overlay">
          <div className="email-modal">
            <h3>使用 Email 登入</h3>
            <input type="email" placeholder="example@gmail.com" value={email} onChange={(e) => setEmail(e.target.value)}/>
            <div className="email-actions">
              <button onClick={handleLoginSubmit}>登入</button>
              <button className="cancel">取消</button>
            </div>
          </div>
        </div>
      );
  }
}

export default EmailLoginModal;
