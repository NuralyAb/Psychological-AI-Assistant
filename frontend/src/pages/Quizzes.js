import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'react-hot-toast';
import { quizAPI } from '../utils/api';
import { AcademicCapIcon, CheckCircleIcon } from '@heroicons/react/24/outline';

const Quizzes = () => {
  const navigate = useNavigate();
  const [quizzes, setQuizzes] = useState([]);
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadQuizzes();
  }, []);

  const loadQuizzes = async () => {
    try {
      const response = await quizAPI.getQuizzes();
      setQuizzes(response.data);
    } catch (error) {
      toast.error('Ошибка загрузки квизов');
    } finally {
      setLoading(false);
    }
  };

  const loadQuiz = async (id) => {
    try {
      const response = await quizAPI.getQuiz(id);
      setSelectedQuiz(response.data);
      setAnswers({});
      setResult(null);
    } catch (error) {
      toast.error('Ошибка загрузки квиза');
    }
  };

  const handleAnswerChange = (questionId, answerIndex) => {
    setAnswers({ ...answers, [questionId]: answerIndex });
  };

  const submitQuiz = async () => {
    if (!selectedQuiz) return;
    
    const unanswered = selectedQuiz.questions.filter(
      q => answers[q.id] === undefined
    );
    
    if (unanswered.length > 0) {
      toast.error(`Ответьте на все вопросы (осталось ${unanswered.length})`);
      return;
    }

    setSubmitting(true);
    try {
      const response = await quizAPI.submitQuiz(selectedQuiz.id, answers);
      const resultData = response.data;
      setResult(resultData);
      
      if (resultData.level_up) {
        toast.success(`Поздравляем! Новый уровень! +${resultData.xp_earned} XP`);
      } else {
        toast.success(`Квиз пройден! +${resultData.xp_earned} XP`);
      }
    } catch (error) {
      toast.error('Ошибка отправки ответов');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-bereke-blue"></div>
      </div>
    );
  }

  if (selectedQuiz && !result) {
    return (
      <div className="p-8 max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow p-8">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">{selectedQuiz.title}</h1>
              {selectedQuiz.description && (
                <p className="text-gray-600 mt-2">{selectedQuiz.description}</p>
              )}
            </div>
            <button
              onClick={() => {
                setSelectedQuiz(null);
                setResult(null);
                setAnswers({});
              }}
              className="text-gray-600 hover:text-gray-900"
            >
              ← Назад к списку
            </button>
          </div>

          <div className="space-y-6">
            {selectedQuiz.questions.map((question, index) => (
              <div key={question.id} className="border border-gray-200 rounded-lg p-6">
                <h3 className="text-lg font-semibold mb-4">
                  {index + 1}. {question.question_text}
                </h3>
                <div className="space-y-2">
                  {question.options.map((option, optIndex) => (
                    <label
                      key={optIndex}
                      className={`flex items-center p-3 border-2 rounded-lg cursor-pointer transition-colors ${
                        answers[question.id] === optIndex
                          ? 'border-bereke-blue bg-bereke-light'
                          : 'border-gray-200 hover:border-gray-300'
                      }`}
                    >
                      <input
                        type="radio"
                        name={`question-${question.id}`}
                        value={optIndex}
                        checked={answers[question.id] === optIndex}
                        onChange={() => handleAnswerChange(question.id, optIndex)}
                        className="mr-3"
                      />
                      <span>{option}</span>
                    </label>
                  ))}
                </div>
              </div>
            ))}
          </div>

          <div className="mt-8 flex justify-end">
            <button
              onClick={submitQuiz}
              disabled={submitting}
              className="bg-bereke-blue text-white px-8 py-3 rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 flex items-center"
            >
              {submitting ? 'Отправка...' : 'Завершить квиз'}
              <CheckCircleIcon className="h-5 w-5 ml-2" />
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (result) {
    return (
      <div className="p-8 max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow p-8 text-center">
          <div className={`text-6xl mb-4 ${result.score >= 80 ? 'text-green-500' : result.score >= 60 ? 'text-yellow-500' : 'text-red-500'}`}>
            {result.score.toFixed(0)}%
          </div>
          <h2 className="text-2xl font-bold mb-2">
            {result.score === 100 ? 'Отлично!' : result.score >= 80 ? 'Хорошо!' : 'Попробуйте еще раз'}
          </h2>
          <p className="text-gray-600 mb-6">
            Правильных ответов: {result.correct_answers} из {result.total_questions}
          </p>
          {result.xp_earned > 0 && (
            <p className="text-lg font-semibold text-bereke-blue mb-6">
              +{result.xp_earned} XP
            </p>
          )}
          <div className="flex space-x-4 justify-center">
            <button
              onClick={() => {
                setSelectedQuiz(null);
                setResult(null);
                setAnswers({});
              }}
              className="bg-gray-200 text-gray-800 px-6 py-2 rounded-lg hover:bg-gray-300"
            >
              К списку квизов
            </button>
            <button
              onClick={() => loadQuiz(selectedQuiz.id)}
              className="bg-bereke-blue text-white px-6 py-2 rounded-lg hover:bg-blue-700"
            >
              Пройти снова
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Квизы по регламентам</h1>
        <p className="text-gray-600 mt-2">
          Проверьте свои знания банковских процедур и регламентов
        </p>
      </div>

      {quizzes.length === 0 ? (
        <div className="bg-white rounded-lg shadow p-12 text-center">
          <AcademicCapIcon className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600">Пока нет доступных квизов</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {quizzes.map((quiz) => (
            <div
              key={quiz.id}
              className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition-shadow cursor-pointer"
              onClick={() => loadQuiz(quiz.id)}
            >
              <div className="flex items-start justify-between mb-4">
                <AcademicCapIcon className="h-12 w-12 text-bereke-blue" />
                {quiz.difficulty && (
                  <span className={`px-2 py-1 rounded text-xs font-medium ${
                    quiz.difficulty === 'easy' ? 'bg-green-100 text-green-800' :
                    quiz.difficulty === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-red-100 text-red-800'
                  }`}>
                    {quiz.difficulty === 'easy' ? 'Легко' : quiz.difficulty === 'medium' ? 'Средне' : 'Сложно'}
                  </span>
                )}
              </div>
              <h3 className="text-xl font-semibold mb-2">{quiz.title}</h3>
              {quiz.description && (
                <p className="text-gray-600 text-sm mb-4">{quiz.description}</p>
              )}
              <div className="flex items-center justify-between text-sm text-gray-500">
                <span>{quiz.questions?.length || 0} вопросов</span>
                <span className="font-semibold text-bereke-blue">+{quiz.xp_reward} XP</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Quizzes;

