import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use(
  (config) => {
    return config;
  },
  (error) => Promise.reject(error)
);

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    return Promise.reject(error);
  }
);

export default api;

export const authAPI = {
  getMe: () => api.get('/auth/me'),
};

export const chatAPI = {
  getMessages: () => api.get('/chat/messages'),
  sendMessage: (data) => api.post('/chat/message', data),
  clearChat: () => api.delete('/chat/messages'),
};

export const gamificationAPI = {
  getXP: () => api.get('/gamification/xp'),
};

