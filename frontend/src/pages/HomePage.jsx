import React, { useEffect, useState } from "react";
import axios from 'axios';
import { ToastContainer, toast } from "react-toastify";
import "react-toastify/dist/ReactToastify.css";

import './HomePage.css'
import TaiwanMap from "../components/TaiwanMap";
import JobList from '../components/JobList';
import LoginPrompt from "../components/LoginPrompt";
import EmailLoginModal from "../components/EmailLoginModal";
import SiteFooter from "../components/SiteFooter";

const API_BASE = import.meta.env.VITE_API_BASE_URL;

function HomePage () {
  const [status, setStatus] = useState(() => {
    return localStorage.getItem("authToken") ? "login" : "logout";
  });
  const [showLoginPrompt, setShowLoginPrompt] = useState(()=>{
    return status === "logout" ? true : false;
  });
  const [showEmailLoginModal, setShowEmailLoginModal] = useState(false);
  const [jobs, setJobs] = useState([]);
  const [title, setTitle] = useState('台灣 的最新職缺資訊');
  const [count, setCount] = useState(0); 

  const cityClick = async (city) => {
    try {
      const res = await axios.get(`${API_BASE}/api/jobs/${city}`,
        {
          headers: {
            Authorization: localStorage.getItem("authToken") ? `Bearer ${localStorage.getItem("authToken")}` : ""
          }
        }
      );

      setJobs(res.data.data);
      setCount(res.data.data.length);
      setTitle(`${city} 的最新職缺資訊`);

    } catch (err) {
      console.log(`獲取地區職缺資訊失敗，失敗原因: ${err}`);
    }
  }

  const searchJobs = async (keyword) => {
    try {
      const res = await axios.get(`${API_BASE}/api/jobs?search=${keyword}`,
        {
          headers: {
            Authorization: localStorage.getItem("authToken") ? `Bearer ${localStorage.getItem("authToken")}` : ""
          }
        }
      );

      setJobs(res.data.data);
      setCount(res.data.data.length);
      setTitle(`${keyword} 相關職缺資訊`);
    }catch (err) {
      console.log(`搜尋職缺失敗，失敗原因: ${err}`);
    }
  }

  const onYes = () => {
    setShowEmailLoginModal(true);
    setShowLoginPrompt(false);
  }

  const onNo = () => {
    setShowEmailLoginModal(false);
    setShowLoginPrompt(false);
  }

  useEffect(() => {
    console.log(status);
    if (status === "login") {
      const token = localStorage.getItem("authToken");
      axios.get(`${API_BASE}/api/user`, {
        headers: {
          Authorization: `Bearer ${token}`
        }
      })
        .then(res => {
          if (res.data.success) {
            toast.success(`歡迎回來，${res.data.data.username}！`, {
              position: "top-left",
              autoClose: 1000,
              hideProgressBar: false,
              closeOnClick: true,
              style: {
                height: "100px"
              }
            });
          } else {
            localStorage.removeItem("authToken");
            setStatus("logout");
            setShowLoginPrompt(true);
          }
          
        })
    };

    axios.get(`${API_BASE}/api/jobs`, {
      headers: {
        Authorization: localStorage.getItem("authToken") ? `Bearer ${localStorage.getItem("authToken")}` : ""
      }
    })
      .then(res => {
        setJobs(res.data.data);
        setCount(res.data.data.length);
      })
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="layout">
      {/*  主內容左右排版 */}
      <ToastContainer />
      <div className="main-content">
        <TaiwanMap onCitySelect={cityClick} />
        <JobList title={title} jobs={jobs} count={count} onSearch={searchJobs} />
      </div>
  
      {/* 登入提示（Yes/No） */}
      <LoginPrompt show={showLoginPrompt} onYes={onYes} onNo={onNo} />
  
      {/* Email 登入視窗 */}
      <EmailLoginModal show={showEmailLoginModal} />
  
      {/* Footer 放在頁面最底 */}
      <SiteFooter />
    </div>
  );
}

export default HomePage