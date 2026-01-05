import React from "react";
import "./SiteFooter.css";

export default function SiteFooter({ userState }) {

  const clickLogout = () => {
    localStorage.removeItem("authToken");
    window.location.reload();
  }

  return (
    <footer className="site-footer">
      <div className="site-footer__inner">
        {/* 左欄：系統管理入口 */}
        <div className="footer-col">
          <div className="footer-title">系統管理</div>
          <p className="footer-text">
            由此進入後台儀表板，進行資料表查詢與操作
          </p>

          <a className="footer-link" href="/admin">
            前往儀表板 →
          </a>
          <div className="footer-link" onClick={clickLogout}>{ userState === "login"? "登出 →": ""}</div>
          <a href="/jobs/members/favorites"
          className="footer-link">{ userState == "login"? "查看收藏職缺 →": ""}</a>
        </div>

        {/* 中欄：專題資訊 */}
        <div className="footer-col">
          <div className="footer-title">平台資訊</div>
          <ul className="footer-list">
            <li>職缺整合比較平台</li>
            <li>資料來源：104 / 1111 </li>
            <li>技術：React + Flask + PostgreSQL</li>
          </ul>
        </div>

        {/* 右欄：聯絡/連結 */}
        <div className="footer-col">
          <div className="footer-title">其他連結</div>
          <ul className="footer-list">
            <li>
              <a className="footer-link" href="#top">
                回到地圖最上方 →
              </a>
            </li>
            <li>
              <a
                className="footer-link"                  
                href="https://github.com/Chi-wq2024/Job_Integration/tree/main"
                target="_blank"
                rel="noreferrer"
              >
                GitHub →
              </a>
            </li>
          </ul>
        </div>
      </div>

      <div className="site-footer__bottom">  
        <span>© {new Date().getFullYear()} Job Integration Platform</span>
      </div>
    </footer>
  );
}
