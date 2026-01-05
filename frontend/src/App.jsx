import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import './App.css'
import HomePage from "./pages/HomePage";
import AdminPage from "./pages/AdminPage";
import AllJobsPage from "./pages/AllJobsPage";
import MemberFavoriteJobs from "./pages/MemberFavoriteJobs";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/jobs" element={<AllJobsPage />} />
        <Route path="/admin" element={<AdminPage />} />
        <Route path="/jobs/members/favorites" element={<MemberFavoriteJobs/>} />
      </Routes>
    </Router>
  ); 
}

export default App
