import React, { useEffect, useState } from "react";
import axios from 'axios';

import './HomePage.css'
import TaiwanMap from "../components/TaiwanMap";
import JobList from '../components/JobList';

function HomePage () {
  const [jobs, setJobs] = useState([]);
  const [title, setTitle] = useState('台灣 的最新職缺資訊');
  const [count, setCount] = useState(0); 

  const cityClick = async (city) => {
    try {
      const res = await fetch(`http://127.0.0.1:5000/jobs/${city}`);
      const data = await res.json();
      setJobs(data.data);
      setCount(data.data.length);
      setTitle(`${city} 的最新職缺資訊`);

    } catch (err) {
      console.log(`獲取地區職缺資訊失敗，失敗原因: ${err}`);
    }
  }

  const searchJobs = async (keyword) => {
    try {
      const res = await fetch(`http://127.0.0.1:5000/jobs?search=${keyword}`);
      const data = await res.json();

      setJobs(data.data);
      setCount(data.data.length);
      setTitle(`${keyword} 相關職缺資訊`);
    }catch (err) {
      console.log(`搜尋職缺失敗，失敗原因: ${err}`);
    }
  }

  useEffect(() => {
    axios.get("http://127.0.0.1:5000/jobs")
      .then(res => {
        setJobs(res.data.data);
        setCount(res.data.data.length);
      })
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="layout">
      <TaiwanMap onCitySelect={cityClick} />
      <JobList title={title} jobs={jobs} count={count} onSearch={searchJobs}/>
    </div>
  )
}

export default HomePage