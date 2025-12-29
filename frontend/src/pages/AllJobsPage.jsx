import { useLocation } from "react-router-dom";
import './AllJobsPage.css'

function AllJobsPage() {
  const location = useLocation();
  const jobs = location.state?.jobs || [];

	return (
		<div>
			<h3>職缺搜尋結果</h3>
			<ul>
				{jobs.map(job => (
					<div className="job" key={job.id}>
						<div className="job_info">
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
						<div className="favorite">{job.like ? "❤️" : "♡"}</div>
					</div>
				))}
			</ul>
		</div>
	);
}

export default AllJobsPage;