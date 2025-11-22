import React from 'react';
import { Navigate } from 'react-router-dom';
import useAuthStore from '../store/authStore';

const HRRoute = ({ children }) => {
  const user = useAuthStore((state) => state.user);

  return children;
};

export default HRRoute;

