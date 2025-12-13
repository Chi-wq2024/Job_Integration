import React from "react";


function DashboardDigest ({job_count, api_active}) {
  
  return (
    <>
      <p>
        總職缺數量: <strong>{job_count}</strong> 筆
      </p>
      <p>
        API 服務狀態:{" "}
        <span style={{ fontWeight: "bold", color: "green" }}>
          {api_active === "success" ? "active" : "inactive"}
        </span>
      </p>
    </>
  )
}

export default DashboardDigest;