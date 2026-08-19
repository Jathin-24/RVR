import React, { useState } from 'react';
import { Upload, FileText, Trash2, AlertCircle } from 'lucide-react';
// import { useAuth } from '../context/AuthContext';
import { documentsAPI } from '../services/api';

const DocumentSidebar = ({ documents, onDocumentsChange, readOnly = false }) => {
    const [uploading, setUploading] = useState(false);
    const [uploadProgress, setUploadProgress] = useState(0);
    const [error, setError] = useState('');
    // const { isAdmin } = useAuth();
    const isAdmin = () => !readOnly;

    const handleFileUpload = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        setError('');
        setUploading(true);
        setUploadProgress(0);

        try {
            await documentsAPI.upload(file, (progress) => {
                setUploadProgress(progress);
            });

            // Refresh documents list
            const response = await documentsAPI.list();
            onDocumentsChange(response.data);

            setUploadProgress(0);
            e.target.value = ''; // Reset file input
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to upload document');
        } finally {
            setUploading(false);
        }
    };

    const handleDelete = async (documentId) => {
        if (!window.confirm('Are you sure you want to delete this document?')) {
            return;
        }

        try {
            await documentsAPI.delete(documentId);

            // Refresh documents list
            const response = await documentsAPI.list();
            onDocumentsChange(response.data);
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to delete document');
        }
    };

    const formatFileSize = (bytes) => {
        if (bytes < 1024) return bytes + ' B';
        if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
        return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
    };

    return (
        <div className="w-80 bg-white border-r border-gray-200 flex flex-col h-full">
            <div className="p-4 border-b border-gray-200">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">Documents</h2>

                {isAdmin() && (
                    <div>
                        <label className="btn-primary w-full cursor-pointer flex items-center justify-center gap-2">
                            <Upload className="w-4 h-4" />
                            {uploading ? `Uploading ${uploadProgress}%` : 'Upload Document'}
                            <input
                                type="file"
                                className="hidden"
                                accept=".txt,.pdf,.docx"
                                onChange={handleFileUpload}
                                disabled={uploading}
                            />
                        </label>

                        {uploading && (
                            <div className="mt-2 bg-gray-200 rounded-full h-2 overflow-hidden">
                                <div
                                    className="bg-primary-600 h-full transition-all duration-300"
                                    style={{ width: `${uploadProgress}%` }}
                                />
                            </div>
                        )}
                    </div>
                )}

                {error && (
                    <div className="mt-3 bg-red-50 border border-red-200 text-red-700 px-3 py-2 rounded-lg text-sm flex items-start gap-2">
                        <AlertCircle className="w-4 h-4 mt-0.5 flex-shrink-0" />
                        <span>{error}</span>
                    </div>
                )}
            </div>

            <div className="flex-1 overflow-y-auto p-4">
                {documents.length === 0 ? (
                    <div className="text-center text-gray-500 mt-8">
                        <FileText className="w-12 h-12 mx-auto mb-2 opacity-50" />
                        <p className="text-sm">No documents uploaded yet</p>
                    </div>
                ) : (
                    <div className="space-y-2">
                        {documents.map((doc) => (
                            <div
                                key={doc.id}
                                className="bg-gray-50 rounded-lg p-3 hover:bg-gray-100 transition-colors"
                            >
                                <div className="flex items-start justify-between gap-2">
                                    <div className="flex-1 min-w-0">
                                        <div className="flex items-center gap-2">
                                            <FileText className="w-4 h-4 text-primary-600 flex-shrink-0" />
                                            <p className="text-sm font-medium text-gray-900 truncate">
                                                {doc.original_name}
                                            </p>
                                        </div>
                                        <p className="text-xs text-gray-500 mt-1">
                                            {formatFileSize(doc.file_size)} • {doc.chunk_count} chunks
                                        </p>
                                        <p className="text-xs text-gray-400 mt-0.5">
                                            By {doc.uploader_name}
                                        </p>
                                    </div>

                                    {isAdmin() && (
                                        <button
                                            onClick={() => handleDelete(doc.id)}
                                            className="text-red-600 hover:text-red-700 p-1 rounded hover:bg-red-50"
                                            title="Delete document"
                                        >
                                            <Trash2 className="w-4 h-4" />
                                        </button>
                                    )}
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default DocumentSidebar;
