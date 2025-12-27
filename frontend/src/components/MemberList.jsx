import React from "react";

function MemberList ({members}) {
  
  return (
    <>
      <table style={{ width: "80%", borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>會員名稱</th>
            <th>Email</th>
            <th>註冊時間</th>
          </tr>
        </thead>
        <tbody>
          {members.map((member) => (
            <tr key={member.id}>
              <td>{member.id}</td>
              <td>{member.username}</td>
              <td>{member.email}</td>
              <td>{member.created_at || "N/A"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  )
}

export default MemberList;