import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Auth API (Removed)
export const authAPI = {};

// Documents API
export const documentsAPI = {
    upload: (file, onProgress) => {
        const formData = new FormData();
        formData.append('file', file);

        return api.post('/api/documents/upload', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
            onUploadProgress: (progressEvent) => {
                if (onProgress) {
                    const percentCompleted = Math.round(
                        (progressEvent.loaded * 100) / progressEvent.total
                    );
                    onProgress(percentCompleted);
                }
            },
        });
    },
    list: () => api.get('/api/documents'),
    delete: (documentId) => api.delete(`/api/documents/${documentId}`),
};

// Chat API
export const chatAPI = {
    query: (query) => api.post('/api/chat/query', { query }),
};

export default api;
