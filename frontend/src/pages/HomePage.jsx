import React, { useEffect, useState } from "react";
import axios from 'axios';
import { getUrlParams } from '../utils/LoginUtils';

import './HomePage.css'
import TaiwanMap from "../components/TaiwanMap";
import JobList from '../components/JobList';

import LoginPrompt from "../components/LoginPrompt";
import EmailLoginModal from "../components/EmailLoginModal";

import SiteFooter from "../components/SiteFooter"; // ✅新增

const FLASK_LOGIN_URL = 'http://localhost:5000/auth/login';

function HomePage () {
  const [jobs, setJobs] = useState([]);
  const [title, setTitle] = useState('台灣 的最新職缺資訊');
  const [count, setCount] = useState(0); 

  // --- 新增的 State 變數 ---
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [userName, setUserName] = useState('');
  const [showPrompt, setShowPrompt] = useState(false); // 控制登入提示 Modal
  const [showWelcome, setShowWelcome] = useState(false); // 控制歡迎訊息

  // --- 新增的函式：處理登入提示按鈕 ---
  const [showEmailModal, setShowEmailModal] = useState(false);

  const handleLoginYes = () => {
    localStorage.setItem("loginPromptShown", "true");
    setShowPrompt(false);
    setShowEmailModal(true);
  };

  const handleLoginNo = () => {
    localStorage.setItem("loginPromptShown", "true");
    setShowPrompt(false);
    setShowEmailModal(false);
  };  

  const cityClick = async (city) => {
    try {
      const res = await fetch(`http://127.0.0.1:5000/jobs/${city}`);
      const data = await res.json();
      setJobs(data.data);
      setCount(data.data.length);
      setTitle(`${city} 的最新職缺資訊`);

    } catch (err) {
      console.log(`獲取地區職缺資訊失敗，失敗原因: ${err}`);
    }
  }

  const searchJobs = async (keyword) => {
    try {
      const res = await fetch(`http://127.0.0.1:5000/jobs?search=${keyword}`);
      const data = await res.json();

      setJobs(data.data);
      setCount(data.data.length);
      setTitle(`${keyword} 相關職缺資訊`);
    }catch (err) {
      console.log(`搜尋職缺失敗，失敗原因: ${err}`);
    }
  }

  useEffect(() => {
    axios.get("http://127.0.0.1:5000/jobs")
      .then(res => {
        setJobs(res.data.data);
        setCount(res.data.data.length);
      })
      .catch(err => console.error(err));


    // 2. 處理登入/註冊流程
    const { token, name, status } = getUrlParams();

    if (status === 'success' && token && name) {
        // A. 處理 OAuth 成功回傳
        localStorage.setItem('authToken', token);
        localStorage.setItem('userName', name);
        
        setIsLoggedIn(true);
        setUserName(name);
        setShowWelcome(true); // 顯示歡迎訊息
        
    } else {
        // B. 檢查 Local Storage 確認是否已登入
        const localToken = localStorage.getItem('authToken');
        const localName = localStorage.getItem('userName');

        if (localToken && localName) {
            // 已登入：直接設定狀態
            setIsLoggedIn(true);
            setUserName(localName);
        } else {
            // C. 第一次訪問：顯示登入提示
            const promptShown = localStorage.getItem('loginPromptShown');
            if (!promptShown) {
                setShowPrompt(true);
            }
        }
    }
  }, []); // 僅在元件載入時執行一次


  // --- 新增的 useEffect：處理歡迎訊息自動消失 ---
  useEffect(() => {
    if (showWelcome) {
        // 5 秒後自動隱藏歡迎訊息
        const timer = setTimeout(() => {
            setShowWelcome(false);
        }, 5000); 
        return () => clearTimeout(timer); // 清理定時器
    }
  }, [showWelcome]);

  return (
    <div className="layout">
      {/* ✅ 主內容左右排版 */}
      <div className="main-content">
        <TaiwanMap onCitySelect={cityClick} />
        <JobList title={title} jobs={jobs} count={count} onSearch={searchJobs} />
      </div>
  
      {/* 右上角歡迎訊息 */}
      {showWelcome && (
        <div className="welcome-message">{userName}，您好！</div>
      )}
  
      {/* 登入提示（Yes/No） */}
      <LoginPrompt
        isOpen={showPrompt}
        onYes={handleLoginYes}
        onNo={handleLoginNo}
      />
  
      {/* Email 登入視窗 */}
      <EmailLoginModal
        isOpen={showEmailModal}
        onClose={() => setShowEmailModal(false)}
      />
  
      {/* ✅ Footer 放在頁面最底 */}
      <SiteFooter />
    </div>
  );
}

export default HomePage