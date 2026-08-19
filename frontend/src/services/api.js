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
// Request interceptor for API calls
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
    login: (credentials) => api.post('/api/auth/login', credentials),
    register: (userData) => api.post('/api/auth/register', userData),
    getCurrentUser: () => api.get('/api/auth/me'),
    getUsers: () => api.get('/api/auth/users'),
    updateUserRole: (userId, role) => api.put(`/api/auth/users/${userId}/role`, { role }),
};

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
