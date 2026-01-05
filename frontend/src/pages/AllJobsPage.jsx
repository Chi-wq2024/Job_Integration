import axios from 'axios';
import { useState } from "react";
import { useLocation } from "react-router-dom";
import './AllJobsPage.css'

function AllJobsPage() {
  const location = useLocation();
  const API_BASE = import.meta.env.VITE_API_BASE_URL;

  const [jobList, setJobList] = useState(location.state?.jobs || []);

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

    if (res.data.success) {
        setJobList(prev =>
          prev.map(job =>
            job.id === jobId ? {...job, like: !job.like}:job
          )
        );

        alert(
          res.data.message === "added successfully"
          ? "已加入收藏！"
          : "已取消收藏！"
        );
    } else {
        alert("更新失敗，請稍後再試！");
    }
  }

	return (
		<div>
			<h3>職缺搜尋結果</h3>
			<ul>
				{jobList.map(job => (
					<div className="job" key={job.id}>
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
			</ul>
		</div>
	);
}

export default AllJobsPage;