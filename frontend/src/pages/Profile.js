import React, { useEffect, useState } from 'react';
import { toast } from 'react-hot-toast';
import { gamificationAPI } from '../utils/api';
import useAuthStore from '../store/authStore';
import { TrophyIcon, FireIcon, AcademicCapIcon } from '@heroicons/react/24/solid';

const Profile = () => {
  const user = useAuthStore((state) => state.user);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      const [xpData, badgesData, statsData] = await Promise.all([
        gamificationAPI.getXP(),
        gamificationAPI.getBadges(),
        gamificationAPI.getStats(),
      ]);

      setStats({
        xp: xpData.data,
        badges: badgesData.data,
        ...statsData.data,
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

  const xp = stats?.xp || {};
  const badges = stats?.badges || [];
  const messageCount = stats?.message_count || 0;
  const quizCount = stats?.quiz_count || 0;

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <div className="bg-white rounded-lg shadow p-8 mb-6">
        <div className="flex items-center space-x-6">
          <div className="h-24 w-24 bg-bereke-blue rounded-full flex items-center justify-center text-white text-3xl font-bold">
            {user?.full_name?.[0] || 'U'}
          </div>
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{user?.full_name}</h1>
            <p className="text-gray-600">{user?.department}</p>
            <p className="text-gray-500 text-sm">{user?.position}</p>
          </div>
        </div>
      </div>

      {/* Level Progress */}
      <div className="bg-white rounded-lg shadow p-6 mb-6">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Уровень {xp.current_level}</h2>
            <p className="text-gray-600">{xp.total_xp} XP</p>
          </div>
          <TrophyIcon className="h-16 w-16 text-yellow-500" />
        </div>
        
        <div className="mb-2">
          <div className="flex justify-between text-sm text-gray-600 mb-1">
            <span>Прогресс до уровня {xp.current_level + 1}</span>
            <span>{xp.xp_to_next_level} XP осталось</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-4">
            <div
              className="bg-bereke-blue h-4 rounded-full transition-all"
              style={{ width: `${xp.level_progress_percent || 0}%` }}
            ></div>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-4 mt-6">
          <div className="bg-gray-50 p-4 rounded-lg">
            <div className="flex items-center">
              <FireIcon className="h-8 w-8 text-orange-500 mr-2" />
              <div>
                <p className="text-sm text-gray-600">Серия дней</p>
                <p className="text-2xl font-bold">{xp.streak_days}</p>
              </div>
            </div>
          </div>
          <div className="bg-gray-50 p-4 rounded-lg">
            <div className="flex items-center">
              <AcademicCapIcon className="h-8 w-8 text-blue-500 mr-2" />
              <div>
                <p className="text-sm text-gray-600">Сообщений</p>
                <p className="text-2xl font-bold">{messageCount}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Badges */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Достижения</h2>
        {badges.length === 0 ? (
          <p className="text-gray-500 text-center py-8">
            Пока нет достижений. Продолжайте активность!
          </p>
        ) : (
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
            {badges.map((badge) => (
              <div
                key={badge.id}
                className="border-2 border-purple-200 rounded-lg p-4 text-center hover:border-purple-400 transition-colors"
              >
                <div className="h-16 w-16 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-2">
                  <span className="text-2xl font-bold text-purple-600">
                    {badge.badge_name[0]}
                  </span>
                </div>
                <h3 className="font-semibold text-sm">{badge.badge_name}</h3>
                <p className="text-xs text-gray-500 mt-1">
                  {new Date(badge.earned_at).toLocaleDateString('ru-RU')}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Stats */}
      <div className="bg-white rounded-lg shadow p-6 mt-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Статистика</h2>
        <div className="grid grid-cols-2 gap-4">
          <div className="p-4 bg-gray-50 rounded-lg">
            <p className="text-sm text-gray-600">Пройдено квизов</p>
            <p className="text-3xl font-bold text-bereke-blue">{quizCount}</p>
          </div>
          <div className="p-4 bg-gray-50 rounded-lg">
            <p className="text-sm text-gray-600">Всего опыта</p>
            <p className="text-3xl font-bold text-green-600">{xp.total_xp} XP</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;

