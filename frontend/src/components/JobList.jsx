import { useEffect, useState } from "react";
import axios from 'axios';
import './JobList.css'

function JobList() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:5000/jobs/台北市")
      .then(res => setJobs(res.data.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="joblist">
    <div className="title">
        <h1>TAIWAN</h1>
        <h1>Job Market Distribution Map</h1>
    </div>

    <div className="content">
        <form action="">
        <div className="search-box">
            <input name="job" type="text" placeholder="輸入工作職稱、公司名、技能專長..."/>
            <input type="submit" value="搜尋"/>
        </div>
        </form>
    </div>

    <div class="jobs">
        {jobs.slice(0, 4).map((job, index) => (
        <div className="job" key={index}>
            <div className="job_title">
            <a href={job.link} target="_blank" rel="noopener noreferrer">
                {job.title}
            </a>
            </div>
            <div className="company">{job.company}</div>
            <div>
            <span className="address">{job.address}</span>
            <span className="salary">{job.salary}</span>
            </div>
        </div>
        ))}
        <div>{">>> 查看更多職缺"}</div>
    </div>
    </div>
  )
}

export default JobList;