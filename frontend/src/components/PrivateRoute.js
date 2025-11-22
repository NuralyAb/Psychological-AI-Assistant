import React from 'react';
import useAuthStore from '../store/authStore';

const PrivateRoute = ({ children }) => {
  const initAuth = useAuthStore((state) => state.initAuth);
  const user = useAuthStore((state) => state.user);

  React.useEffect(() => {
    if (!user) {
      initAuth();
    }
  }, [user, initAuth]);

  return children;
};

export default PrivateRoute;

