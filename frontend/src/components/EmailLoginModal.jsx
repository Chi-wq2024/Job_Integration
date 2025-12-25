import React, { useState } from "react";
import axios from "axios";
import "./EmailLoginModal.css";

const API = "http://localhost:5000/auth/email-login";

function EmailLoginModal({ isOpen, onClose }) {
  const [email, setEmail] = useState("");

  if (!isOpen) return null; // ✅ 不開時完全不佔版面

  const handleSubmit = async () => {
    if (!email) return alert("請輸入 Email");
    const res = await axios.post("http://localhost:5000/auth/email-login",
  { email },
  { headers: { "Content-Type": "application/json" } }
);
    window.location.href = res.data.redirect_url;
  };

  return (
    <div className="email-overlay">
      <div className="email-modal">
        <h3>使用 Email 登入</h3>
        <input
          type="email"
          placeholder="example@gmail.com"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <div className="email-actions">
          <button onClick={handleSubmit}>登入</button>
          <button className="cancel" onClick={onClose}>取消</button>
        </div>
      </div>
    </div>
  );
}

export default EmailLoginModal;
