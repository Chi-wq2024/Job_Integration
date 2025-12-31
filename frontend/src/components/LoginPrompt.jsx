import React from "react";
import "./LoginPrompt.css";

function LoginPrompt({ show, onYes, onNo }) {
  /* 如果狀態為 logout */
  if (show) {
    return (
      <div className="login-toast">
        <div className="login-toast-title">會員專屬功能提示</div>
        <div className="login-toast-text">
          是否要以信箱登入成為會員，享受完整功能？
        </div>

        <div className="login-toast-actions">
          <button className="btn-yes" onClick={onYes}>Yes，我要登入</button>
          <button className="btn-no" onClick={onNo}>No，稍後再說</button>
        </div>
      </div>
    );
  } else {
    return null;
  }
}

export default LoginPrompt;