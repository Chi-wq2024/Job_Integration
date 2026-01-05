import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from 'axios';

import "./JobList.css"
import "./LoginPrompt"

const API_BASE = import.meta.env.VITE_API_BASE_URL;

function JobList({title, jobs, count, onSearch}) {
  console.log(jobs)

  const [keyword, setKeyword] = useState("");
  const navigate = useNavigate();
  const handleViewAll = () => {
    navigate("/jobs", { state: { jobs }})
  }

  const handleFavorite = async (jobId) => {
    const token = localStorage.getItem("authToken");
    if (!token) {
      alert("請先登入!");
      return;
    }
    const res = await axios.post(
      `${API_BASE}/api/jobs`,
      {job_id: jobId},
      {
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json"
        }
      }
    );

    if (res.data.success && res.data.message === "removed successfully") {
        alert("已取消收藏！");
        window.location.reload();
    } else if (res.data.success && res.data.message === "added successfully") {
        alert("已加入收藏！");
        window.location.reload();
    } else {
        alert("更新失敗，請稍後再試！");
    }
  };

  return (
    <div className="joblist">
    <div className="title">
        <h1>TAIWAN</h1>
        <h1>Job Market Distribution Map</h1>
    </div>

    <div className="content">
        <form className="search-box" onSubmit={(e) => {
            e.preventDefault();
            onSearch(keyword);
        }} method="get">
        <input 
            name="job" 
            type="text" 
            placeholder="輸入工作職稱、公司名、技能專長..." 
            value={keyword} 
            onChange={(e) => setKeyword(e.target.value)}
        />
        <input type="submit" value="搜尋"/>
        </form>
    </div>

    <div className="jobs">
        <div className="jobs_title">
            <h3 className="city">{title}</h3>
            <h3 className="count">總共 {count} 筆資料</h3>
        </div>
        {jobs.slice(0, 4).map((job, index) => (
        <div className="job" key={index}>
            <div className="job_info">
                <div className="job_title">
                    <a href={job.link} target="_blank" rel="noopener noreferrer">
                        {job.title}
                    </a>
                </div>
                <div className={`job_origin_${job.origin}`}>{job.origin}</div>
                <div className="company">{job.company}</div>
                <div>
                    <div className="address">職缺地點: {job.address}</div>
                    <div className="salary">薪資範圍: {job.salary}</div>
                </div>
            </div>
            <div className="favorite" onClick={()=>handleFavorite(job.id)}>{job.like ? "❤️" : "♡"}</div>
        </div>
        ))}
        <div className="view_all" onClick={handleViewAll}>{">>> 查看更多職缺"}</div>
    </div>
    </div>
  )
}

export default JobList;