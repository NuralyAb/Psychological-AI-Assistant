import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { toast } from 'react-hot-toast';
import { gamificationAPI, chatAPI } from '../utils/api';
import useAuthStore from '../store/authStore';
import {
  ChatBubbleLeftRightIcon,
  AcademicCapIcon,
  TrophyIcon,
  FireIcon,
} from '@heroicons/react/24/outline';

const Dashboard = () => {
  const user = useAuthStore((state) => state.user);
  const [stats, setStats] = useState(null);
  const [conversations, setConversations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [xpData, badgesData, conversationsData] = await Promise.all([
        gamificationAPI.getXP(),
        gamificationAPI.getBadges(),
        chatAPI.getConversations().catch(() => ({ data: [] })),
      ]);

      setStats({
        xp: xpData.data,
        badges: badgesData.data,
        conversations: conversationsData.data || [],
      });
    } catch (error) {
      toast.error('Ошибка загрузки данных');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-bereke-blue"></div>
      </div>
    );
  }

  const xp = stats?.xp || { total_xp: 0, current_level: 1, streak_days: 0 };
  const badges = stats?.badges || [];
  const recentConversations = (stats?.conversations || []).slice(0, 3);

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">
          Добро пожаловать, {user?.full_name}!
        </h1>
        <p className="text-gray-600 mt-2">
          {user?.department} • {user?.position}
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Уровень</p>
              <p className="text-3xl font-bold text-bereke-blue">{xp.current_level}</p>
            </div>
            <TrophyIcon className="h-12 w-12 text-yellow-500" />
          </div>
          <div className="mt-4">
            <div className="flex justify-between text-sm mb-1">
              <span>Опыт: {xp.total_xp} XP</span>
              <span>{xp.xp_to_next_level} до следующего уровня</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div
                className="bg-bereke-blue h-2 rounded-full transition-all"
                style={{ width: `${xp.level_progress_percent || 0}%` }}
              ></div>
            </div>
          </div>
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Серия дней</p>
              <p className="text-3xl font-bold text-orange-500">{xp.streak_days}</p>
            </div>
            <FireIcon className="h-12 w-12 text-orange-500" />
          </div>
          <p className="text-sm text-gray-600 mt-2">Дней активности подряд</p>
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Бейджи</p>
              <p className="text-3xl font-bold text-purple-500">{badges.length}</p>
            </div>
            <div className="flex space-x-1">
              {badges.slice(0, 3).map((badge, idx) => (
                <div
                  key={idx}
                  className="h-12 w-12 bg-purple-100 rounded-full flex items-center justify-center text-purple-600 font-bold"
                >
                  {badge.badge_name[0]}
                </div>
              ))}
            </div>
          </div>
          <p className="text-sm text-gray-600 mt-2">Получено достижений</p>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        <Link
          to="/chat"
          className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow"
        >
          <div className="flex items-center">
            <ChatBubbleLeftRightIcon className="h-12 w-12 text-bereke-blue mr-4" />
            <div>
              <h3 className="text-xl font-semibold">Чат с ментором</h3>
              <p className="text-gray-600">Получите поддержку и советы</p>
            </div>
          </div>
        </Link>

        <Link
          to="/quizzes"
          className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow"
        >
          <div className="flex items-center">
            <AcademicCapIcon className="h-12 w-12 text-green-500 mr-4" />
            <div>
              <h3 className="text-xl font-semibold">Пройдите квиз</h3>
              <p className="text-gray-600">Проверьте знания регламентов</p>
            </div>
          </div>
        </Link>
      </div>

      {/* Recent Conversations */}
      {recentConversations.length > 0 && (
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4">Недавние диалоги</h2>
          <div className="space-y-3">
            {recentConversations.map((conv) => (
              <Link
                key={conv.id}
                to={`/chat?conversation=${conv.id}`}
                className="block p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <h3 className="font-medium">{conv.title || 'Новый диалог'}</h3>
                <p className="text-sm text-gray-600">
                  {conv.messages?.length || 0} сообщений
                </p>
              </Link>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;

