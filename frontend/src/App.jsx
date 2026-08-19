import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import UserDashboard from './pages/UserDashboard';
import AdminDashboard from './pages/AdminDashboard';

function App() {
    return (
        <BrowserRouter>
            <Routes>
                {/* User routes */}
                <Route path="/" element={<UserDashboard />} />

                {/* Admin routes */}
                <Route path="/admin" element={<AdminDashboard />} />

                {/* Catch all - redirect to user dashboard */}
                <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
        </BrowserRouter>
    );
}

export default App;
