import React, { useEffect, useState } from 'react';
import { toast } from 'react-hot-toast';
import { learningAPI } from '../utils/api';
import { BookOpenIcon, CheckCircleIcon } from '@heroicons/react/24/outline';
import { CheckCircleIcon as CheckCircleSolid } from '@heroicons/react/24/solid';

const Learning = () => {
  const [content, setContent] = useState([]);
  const [selectedContent, setSelectedContent] = useState(null);
  const [progress, setProgress] = useState([]);
  const [loading, setLoading] = useState(true);
  const [completing, setCompleting] = useState(false);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [contentResponse, progressResponse] = await Promise.all([
        learningAPI.getContent(),
        learningAPI.getProgress(),
      ]);
      setContent(contentResponse.data);
      setProgress(progressResponse.data);
    } catch (error) {
      toast.error('Ошибка загрузки материалов');
    } finally {
      setLoading(false);
    }
  };

  const loadContentItem = async (id) => {
    try {
      const response = await learningAPI.getContentItem(id);
      setSelectedContent(response.data);
    } catch (error) {
      toast.error('Ошибка загрузки материала');
    }
  };

  const completeContent = async (id) => {
    setCompleting(true);
    try {
      const response = await learningAPI.completeContent(id);
      if (response.data.level_up) {
        toast.success(`Поздравляем! Новый уровень! +${response.data.xp_earned} XP`);
      } else {
        toast.success(`Материал изучен! +${response.data.xp_earned} XP`);
      }
      await loadData();
      if (selectedContent && selectedContent.id === id) {
        await loadContentItem(id);
      }
    } catch (error) {
      toast.error('Ошибка завершения материала');
    } finally {
      setCompleting(false);
    }
  };

  const getProgressForContent = (contentId) => {
    const prog = progress.find(p => p.content_id === contentId);
    return prog ? prog.progress_percent : 0;
  };

  const isCompleted = (contentId) => {
    const prog = progress.find(p => p.content_id === contentId);
    return prog ? prog.completed : false;
  };

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-bereke-blue"></div>
      </div>
    );
  }

  if (selectedContent) {
    return (
      <div className="p-8 max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow p-8">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">{selectedContent.title}</h1>
              {selectedContent.topic && (
                <span className="inline-block mt-2 px-3 py-1 bg-bereke-light text-bereke-blue rounded-full text-sm">
                  {selectedContent.topic}
                </span>
              )}
            </div>
            <button
              onClick={() => setSelectedContent(null)}
              className="text-gray-600 hover:text-gray-900"
            >
              ← Назад
            </button>
          </div>

          <div className="prose max-w-none mb-8">
            <div className="whitespace-pre-wrap text-gray-700 leading-relaxed">
              {selectedContent.content}
            </div>
          </div>

          <div className="flex items-center justify-between pt-6 border-t border-gray-200">
            <div className="text-sm text-gray-600">
              {selectedContent.xp_reward > 0 && (
                <span className="font-semibold text-bereke-blue">
                  +{selectedContent.xp_reward} XP за изучение
                </span>
              )}
            </div>
            <button
              onClick={() => completeContent(selectedContent.id)}
              disabled={completing || selectedContent.completed}
              className={`px-6 py-2 rounded-lg transition-colors flex items-center ${
                selectedContent.completed
                  ? 'bg-green-100 text-green-800 cursor-not-allowed'
                  : 'bg-bereke-blue text-white hover:bg-blue-700'
              }`}
            >
              {selectedContent.completed ? (
                <>
                  <CheckCircleSolid className="h-5 w-5 mr-2" />
                  Изучено
                </>
              ) : (
                <>
                  <CheckCircleIcon className="h-5 w-5 mr-2" />
                  {completing ? 'Завершение...' : 'Завершить изучение'}
                </>
              )}
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Обучение и развитие</h1>
        <p className="text-gray-600 mt-2">
          Изучайте банковские регламенты и процедуры
        </p>
      </div>

      {content.length === 0 ? (
        <div className="bg-white rounded-lg shadow p-12 text-center">
          <BookOpenIcon className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600">Пока нет доступных материалов</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {content.map((item) => {
            const progressPercent = getProgressForContent(item.id);
            const completed = isCompleted(item.id);

            return (
              <div
                key={item.id}
                className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition-shadow cursor-pointer"
                onClick={() => loadContentItem(item.id)}
              >
                <div className="flex items-start justify-between mb-4">
                  <BookOpenIcon className="h-12 w-12 text-bereke-blue" />
                  {completed && (
                    <CheckCircleSolid className="h-6 w-6 text-green-500" />
                  )}
                </div>
                <h3 className="text-xl font-semibold mb-2">{item.title}</h3>
                {item.topic && (
                  <span className="inline-block mb-2 px-2 py-1 bg-bereke-light text-bereke-blue rounded text-xs">
                    {item.topic}
                  </span>
                )}
                <div className="mt-4">
                  {progressPercent > 0 && (
                    <div className="mb-2">
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-bereke-blue h-2 rounded-full transition-all"
                          style={{ width: `${progressPercent}%` }}
                        ></div>
                      </div>
                      <p className="text-xs text-gray-600 mt-1">{progressPercent}% изучено</p>
                    </div>
                  )}
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-500">{item.content_type || 'Материал'}</span>
                    {item.xp_reward > 0 && (
                      <span className="font-semibold text-bereke-blue">+{item.xp_reward} XP</span>
                    )}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

export default Learning;

