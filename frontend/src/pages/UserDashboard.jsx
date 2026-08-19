import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { GraduationCap, Shield } from 'lucide-react';
import { documentsAPI } from '../services/api';
import DocumentSidebar from '../components/DocumentSidebar';
import ChatInterface from '../components/ChatInterface';

const UserDashboard = () => {
    const [documents, setDocuments] = useState([]);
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
                            <p className="text-sm font-medium text-gray-900">Guest User</p>
                            <span className="px-2 py-1 rounded text-xs font-medium bg-gray-100 text-gray-800">
                                Student View
                            </span>
                        </div>

                        <Link
                            to="/admin"
                            className="btn-secondary flex items-center gap-2"
                        >
                            <Shield className="w-4 h-4" />
                            Admin Panel
                        </Link>
                    </div>
                </div>
            </header>

            {/* Main content */}
            <div className="flex-1 flex overflow-hidden">
                <DocumentSidebar
                    documents={documents}
                    onDocumentsChange={setDocuments}
                    readOnly={true}
                />
                <ChatInterface />
            </div>
        </div>
    );
};

export default UserDashboard;
