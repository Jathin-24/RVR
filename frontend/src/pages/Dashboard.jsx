import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { LogOut, GraduationCap, Settings } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { documentsAPI } from '../services/api';
import DocumentSidebar from '../components/DocumentSidebar';
import ChatInterface from '../components/ChatInterface';
import AdminPanel from '../components/AdminPanel';

const Dashboard = () => {
    const [documents, setDocuments] = useState([]);
    const [showAdminPanel, setShowAdminPanel] = useState(false);
    const { user, logout, isSuperAdmin } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        loadDocuments();
    }, []);

    const loadDocuments = async () => {
        try {
            const response = await documentsAPI.list();
            setDocuments(response.data);
        } catch (error) {
            console.error('Failed to load documents:', error);
        }
    };

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const getRoleBadge = () => {
        const roleColors = {
            super_admin: 'bg-purple-100 text-purple-800',
            admin: 'bg-blue-100 text-blue-800',
            user: 'bg-gray-100 text-gray-800',
        };

        return (
            <span className={`px-2 py-1 rounded text-xs font-medium ${roleColors[user.role]}`}>
                {user.role.replace('_', ' ')}
            </span>
        );
    };

    return (
        <div className="h-screen flex flex-col">
            {/* Header */}
            <header className="bg-white border-b border-gray-200 px-6 py-4">
                <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                        <div className="bg-primary-600 p-2 rounded-lg">
                            <GraduationCap className="w-6 h-6 text-white" />
                        </div>
                        <div>
                            <h1 className="text-xl font-bold text-gray-900">
                                RVR & JC College
                            </h1>
                            <p className="text-sm text-gray-600">Document Retrieval Chatbot</p>
                        </div>
                    </div>

                    <div className="flex items-center gap-4">
                        <div className="text-right">
                            <p className="text-sm font-medium text-gray-900">{user.name}</p>
                            <div className="flex items-center gap-2 justify-end">
                                <p className="text-xs text-gray-500">{user.email}</p>
                                {getRoleBadge()}
                            </div>
                        </div>

                        {isSuperAdmin() && (
                            <button
                                onClick={() => setShowAdminPanel(true)}
                                className="btn-secondary flex items-center gap-2"
                            >
                                <Settings className="w-4 h-4" />
                                Manage Users
                            </button>
                        )}

                        <button
                            onClick={handleLogout}
                            className="btn-secondary flex items-center gap-2"
                        >
                            <LogOut className="w-4 h-4" />
                            Logout
                        </button>
                    </div>
                </div>
            </header>

            {/* Main content */}
            <div className="flex-1 flex overflow-hidden">
                <DocumentSidebar documents={documents} onDocumentsChange={setDocuments} />
                <ChatInterface />
            </div>

            {/* Admin panel modal */}
            {showAdminPanel && (
                <AdminPanel onClose={() => setShowAdminPanel(false)} />
            )}
        </div>
    );
};

export default Dashboard;
