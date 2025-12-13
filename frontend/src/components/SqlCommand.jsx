import React, {useState } from "react";

function SqlCommand () {

  const [sqlQuery, setSqlQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [queryResult, setQueryResult] = useState(null);
  const [errorMsg, setErrorMsg] = useState("")

  const typeSQLCommand = async () => {
    // 1. 開始查詢時，設定Loading為True，表示正在查詢中
    setLoading(true);
    
    // 2. 向後端發送請求
    try {
      const res = await fetch("http://127.0.0.1:5000/query", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({sql_query: sqlQuery})
      })
      const data = await res.json();
      setQueryResult(data.data);
    } catch (err) {
      setErrorMsg(err || "未知錯誤")
    }

    // 3. 查詢完成後，不會成功或失敗都要將Loading狀態重新改為False，表示查詢完成
    setLoading(false);
  }

  return (
    <>
      <form onSubmit={(e) => {
        e.preventDefault();
        typeSQLCommand(sqlQuery);
      }}>
        <textarea
          rows="5"
          cols="80"
          value={sqlQuery}
          onChange={(e) => setSqlQuery(e.target.value)}
          placeholder="請輸入 SELECT 查詢語句，例如: SELECT * FROM members WHERE id = 1;"
        />
        <br />
        <button type="submit">執行查詢</button>
      </form>

      <h3 style={{ marginTop: "20px" }}>查詢結果:</h3>

      <div>
        {/* 如果頁面還在查詢就顯示"正在查詢" */}
        {loading && <p>正在執行查詢...</p>}
        {/* 如果發生錯誤，就顯示"查詢錯誤" */}
        {errorMsg && <p style={{ color: "red" }}>錯誤：{errorMsg}</p>}

        {!loading && queryResult !== null && (
          queryResult.rows.length === 0 ? (
            <p>查詢結果為空。</p>
          ):(
            <table className="query_result_table">
              <thead>
                <tr>
                    {queryResult.headers.map((header) => (
                      <th className="record" key={header}>
                        {header}
                      </th>
                    ))}
                </tr>
              </thead>

              <tbody>
                {queryResult.rows.map((row, index) => (
                  <tr key={index}>
                    {row.map((cell, i) => (
                      <td key={i} style={{ padding: "8px" }}>
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table> 
          )
        )}
      </div>
    </>
  )
}

export default SqlCommand;