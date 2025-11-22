import { create } from 'zustand';
import { authAPI } from '../utils/api';

const useAuthStore = create((set) => ({
  user: null,
  isAuthenticated: true, // Always authenticated (no login required)

  setUser: (user) => {
    set({ user, isAuthenticated: true });
  },

  initAuth: async () => {
    try {
      const response = await authAPI.getMe();
      set({
        user: response.data,
        isAuthenticated: true,
      });
    } catch (error) {
      console.error('Failed to load user info', error);
      set({
        user: { 
          id: 'default',
          email: 'default@bereke.kz', 
          full_name: 'Default User',
          department: 'Общий',
          position: 'Сотрудник',
          role: 'employee'
        },
        isAuthenticated: true,
      });
    }
  },
}));

export default useAuthStore;

