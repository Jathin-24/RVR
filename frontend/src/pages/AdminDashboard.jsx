import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { GraduationCap, MessageSquare } from 'lucide-react';
import { documentsAPI } from '../services/api';
import DocumentSidebar from '../components/DocumentSidebar';

const AdminDashboard = () => {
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
                                RVR & JC College (Admin)
                            </h1>
                            <p className="text-sm text-gray-600">Document Management System</p>
                        </div>
                    </div>

                    <div className="flex items-center gap-4">
                        <div className="text-right">
                            <p className="text-sm font-medium text-gray-900">System Admin</p>
                            <span className="px-2 py-1 rounded text-xs font-medium bg-purple-100 text-purple-800">
                                admin
                            </span>
                        </div>

                        <Link
                            to="/"
                            className="btn-secondary flex items-center gap-2"
                        >
                            <MessageSquare className="w-4 h-4" />
                            Go to Chat
                        </Link>
                    </div>
                </div>
            </header>

            {/* Main content */}
            <div className="flex-1 flex overflow-hidden">
                <div className="flex-1 flex flex-col items-center justify-center bg-gray-50 text-gray-500">
                    <div className="max-w-md text-center">
                        <h2 className="text-2xl font-bold text-gray-900 mb-2">Document Management</h2>
                        <p className="mb-6">Upload, view, and delete documents for the RAG system using the sidebar.</p>
                        <div className="p-6 bg-white rounded-xl border border-gray-200 shadow-sm text-left">
                            <h3 className="font-semibold text-gray-900 mb-2">Instructions:</h3>
                            <ul className="list-disc list-inside space-y-2 text-sm">
                                <li>Use the <b>Upload</b> button to add new documents.</li>
                                <li>Supported formats: .txt, .pdf, .docx</li>
                                <li>The system will automatically chunk and embed documents.</li>
                                <li>Use the <b>Trash</b> icon to remove unwanted documents.</li>
                            </ul>
                        </div>
                    </div>
                </div>
                <DocumentSidebar
                    documents={documents}
                    onDocumentsChange={setDocuments}
                    readOnly={false}
                />
            </div>
        </div>
    );
};

export default AdminDashboard;
