import React, { useState, useEffect } from "react";
import axios from 'axios';

import "./AdminPage.css";
import DashboardDigest from "../components/DashboardDigest"
import MemberList from "../components/MemberList"
import SqlCommand from "../components/SqlCommand"

const API_BASE = import.meta.env.VITE_API_BASE_URL;

function AdminPage () {
  const [job_count, setCount] = useState(0);
  const [api_active, setActive] = useState("inactive")
  const [members, setMembers] = useState([])

  useEffect(() => {
    axios.get(`${API_BASE}/api/jobs`)
      .then(res => {
        const jobsData = res.data.data || [];
        setCount(jobsData.length);
        setActive(res.data.status || "inactive");
      })
      .catch(err => console.error(err));
  }, []);

  useEffect(() => {
    axios.get(`${API_BASE}/api/members`)
      .then(res => {
        setMembers(res.data.data || []);
      })
      .catch(err => console.error(err));
  }, [])

  return (
    <div className="admin-page">
      <h1>📋 系統管理儀表板</h1>
  
      <h2>系統總覽</h2>
      <DashboardDigest job_count={job_count} api_active={api_active} />
  
      <h2>🧑‍💻 會員列表</h2>
      <div className="table-scroll">
        <MemberList members={members} />
      </div>
  
      <h2>🔎 SQL 查詢工具 (DBA Only)</h2>
      <SqlCommand />
    </div>
  );  
};

export default AdminPage;
