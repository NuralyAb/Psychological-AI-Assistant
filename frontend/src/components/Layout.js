import React, { useState } from 'react';
import { Outlet, Link, useLocation } from 'react-router-dom';
import useAuthStore from '../store/authStore';
import { ChatBubbleLeftRightIcon } from '@heroicons/react/24/outline';

const Layout = () => {
  const location = useLocation();
  const user = useAuthStore((state) => state.user);
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const navigation = [
    { name: 'Чат с ментором', href: '/chat', icon: ChatBubbleLeftRightIcon },
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <div className="flex h-screen bg-gray-50">
      <div
        className={`${
          sidebarOpen ? 'w-64' : 'w-20'
        } bg-bereke-dark text-white transition-all duration-300 flex flex-col`}
      >
        <div className="p-6">
          <h1 className={`text-2xl font-bold ${sidebarOpen ? '' : 'hidden'}`}>
            Bereke Mentor
          </h1>
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="mt-2 text-gray-300 hover:text-white"
          >
            {sidebarOpen ? '←' : '→'}
          </button>
        </div>

        <nav className="flex-1 px-4 space-y-2">
          {navigation.map((item) => (
            <Link
              key={item.name}
              to={item.href}
              className={`flex items-center px-4 py-3 rounded-lg transition-colors ${
                isActive(item.href)
                  ? 'bg-bereke-blue text-white'
                  : 'text-gray-300 hover:bg-gray-700'
              }`}
            >
              <item.icon className="h-6 w-6 flex-shrink-0" />
              {sidebarOpen && <span className="ml-3">{item.name}</span>}
            </Link>
          ))}
        </nav>

        <div className="p-4 border-t border-gray-700">
          <div className={`${sidebarOpen ? '' : 'hidden'} mb-2`}>
            <p className="text-sm font-medium">{user?.full_name || 'Пользователь'}</p>
            <p className="text-xs text-gray-400">{user?.department || 'Bereke Bank'}</p>
          </div>
        </div>
      </div>

      <div className="flex-1 overflow-hidden flex flex-col">
        <Outlet />
      </div>
    </div>
  );
};

export default Layout;
