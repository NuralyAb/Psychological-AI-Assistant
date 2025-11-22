import React, { useEffect, useState } from 'react';
import { toast } from 'react-hot-toast';
import { analyticsAPI } from '../utils/api';
import {
  ChartBarIcon,
  UserGroupIcon,
  TrendingUpIcon,
  ExclamationTriangleIcon,
} from '@heroicons/react/24/outline';

const HRDashboard = () => {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      const response = await analyticsAPI.getHRDashboard();
      setDashboard(response.data);
    } catch (error) {
      toast.error('Ошибка загрузки аналитики');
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

  if (!dashboard) return null;

  const getRiskColor = (riskLevel) => {
    switch (riskLevel) {
      case 'high':
        return 'text-red-600 bg-red-100';
      case 'medium':
        return 'text-yellow-600 bg-yellow-100';
      default:
        return 'text-green-600 bg-green-100';
    }
  };

  const getRiskLabel = (riskLevel) => {
    switch (riskLevel) {
      case 'high':
        return 'Высокий';
      case 'medium':
        return 'Средний';
      default:
        return 'Низкий';
    }
  };

  const moodEmoji = dashboard.average_mood_score > 0.3 
    ? '😊' 
    : dashboard.average_mood_score < -0.3 
    ? '😔' 
    : '😐';

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">HR Аналитика</h1>
        <p className="text-gray-600 mt-2">Анонимная аналитика и мониторинг рисков</p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Всего сотрудников</p>
              <p className="text-3xl font-bold text-bereke-blue">{dashboard.total_users}</p>
            </div>
            <UserGroupIcon className="h-12 w-12 text-bereke-blue" />
          </div>
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Активных сегодня</p>
              <p className="text-3xl font-bold text-green-600">{dashboard.active_users_today}</p>
            </div>
            <TrendingUpIcon className="h-12 w-12 text-green-600" />
          </div>
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Среднее настроение</p>
              <p className="text-3xl font-bold">
                {moodEmoji} {dashboard.average_mood_score.toFixed(2)}
              </p>
            </div>
            <ChartBarIcon className="h-12 w-12 text-purple-600" />
          </div>
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Квизов пройдено</p>
              <p className="text-3xl font-bold text-orange-600">
                {dashboard.gamification_stats?.quizzes_completed || 0}
              </p>
            </div>
            <ChartBarIcon className="h-12 w-12 text-orange-600" />
          </div>
        </div>
      </div>

      {/* Risk Analytics */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <div className="flex items-center mb-6">
          <ExclamationTriangleIcon className="h-8 w-8 text-red-600 mr-3" />
          <h2 className="text-2xl font-bold text-gray-900">Аналитика рисков увольнения</h2>
        </div>
        
        {dashboard.risk_analytics && dashboard.risk_analytics.length > 0 ? (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-200">
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Департамент</th>
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Уровень риска</th>
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Оценка риска</th>
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Сотрудников</th>
                </tr>
              </thead>
              <tbody>
                {dashboard.risk_analytics.map((risk, idx) => (
                  <tr key={idx} className="border-b border-gray-100 hover:bg-gray-50">
                    <td className="py-3 px-4">{risk.department || 'Не указан'}</td>
                    <td className="py-3 px-4">
                      <span className={`px-3 py-1 rounded-full text-sm font-medium ${getRiskColor(risk.risk_level)}`}>
                        {getRiskLabel(risk.risk_level)}
                      </span>
                    </td>
                    <td className="py-3 px-4">
                      <div className="flex items-center">
                        <div className="w-32 bg-gray-200 rounded-full h-2 mr-2">
                          <div
                            className={`h-2 rounded-full ${
                              risk.risk_level === 'high' ? 'bg-red-600' :
                              risk.risk_level === 'medium' ? 'bg-yellow-600' : 'bg-green-600'
                            }`}
                            style={{ width: `${risk.risk_score * 100}%` }}
                          ></div>
                        </div>
                        <span className="text-sm text-gray-600">{(risk.risk_score * 100).toFixed(1)}%</span>
                      </div>
                    </td>
                    <td className="py-3 px-4">{risk.employee_count}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="text-gray-500 text-center py-8">Нет данных о рисках</p>
        )}
      </div>

      {/* Top Departments */}
      <div className="bg-white rounded-lg shadow p-6 mb-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Топ департаментов по активности</h2>
        {dashboard.top_departments_by_activity && dashboard.top_departments_by_activity.length > 0 ? (
          <div className="space-y-4">
            {dashboard.top_departments_by_activity.map((dept, idx) => (
              <div key={idx} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                <div className="flex items-center">
                  <div className="h-10 w-10 bg-bereke-blue text-white rounded-full flex items-center justify-center font-bold mr-3">
                    {idx + 1}
                  </div>
                  <div>
                    <p className="font-semibold">{dept.department || 'Не указан'}</p>
                    <p className="text-sm text-gray-600">{dept.active_users} активных пользователей</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-500 text-center py-8">Нет данных</p>
        )}
      </div>

      {/* Learning Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Статистика обучения</h3>
          <div className="space-y-3">
            <div className="flex justify-between">
              <span className="text-gray-600">Активных обучающихся</span>
              <span className="font-semibold">
                {dashboard.learning_statistics?.users_learning || 0}
              </span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600">Всего прогресса</span>
              <span className="font-semibold">
                {dashboard.learning_statistics?.total_progress || 0}
              </span>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Геймификация</h3>
          <div className="space-y-3">
            <div className="flex justify-between">
              <span className="text-gray-600">Квизов пройдено</span>
              <span className="font-semibold">
                {dashboard.gamification_stats?.quizzes_completed || 0}
              </span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600">Активных обучающихся</span>
              <span className="font-semibold">
                {dashboard.gamification_stats?.active_learners || 0}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HRDashboard;

