import React, { useEffect, useState } from "react";
import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL;

function MemberFavoriteJobsPage() {

    const [jobList, setJobList] = useState([])
    const [user_id, setUserId] = useState()
    const [username, setUsername] = useState("")

    useEffect(()=>{
        const token = localStorage.getItem("authToken");
        axios.get(`${API_BASE}/api/user`, {
            headers: {
            Authorization: `Bearer ${token}`
            }
        })
        .then(res => {
          if (res.data.success) {
            setUserId(res.data.data.id);
            setUsername(res.data.data.username)
          }
        });
    }, []);

    useEffect(()=>{
        axios.get(`${API_BASE}/api/members/${user_id}/jobs`)
        .then(res=>{
            if (res.data.success) {
                setJobList(res.data.data);
            }
        });
    }, [user_id])

    const handleFavorite = async (jobId) => {
        const token = localStorage.getItem("authToken");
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

        window.location.reload()
    }

    return (
		<div>
			<h3>{username} 收藏的職缺</h3>
            {jobList.length === 0 ? (
            <p>目前尚無收藏</p>
            ) : (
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
            )}
		</div>
	);
}

export default MemberFavoriteJobsPage;