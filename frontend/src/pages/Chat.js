import React, { useState, useEffect, useRef } from 'react';
import { toast } from 'react-hot-toast';
import { chatAPI, gamificationAPI } from '../utils/api';
import { PaperAirplaneIcon, TrophyIcon, TrashIcon } from '@heroicons/react/24/outline';

const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [sending, setSending] = useState(false);
  const [xp, setXp] = useState({ total_xp: 0, current_level: 1, level_progress_percent: 0 });
  const messagesEndRef = useRef(null);

  useEffect(() => {
    loadMessages();
    loadXP();
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const loadMessages = async () => {
    try {
      const response = await chatAPI.getMessages();
      setMessages(response.data || []);
    } catch (error) {
      console.error('Error loading messages:', error);
    }
  };

  const loadXP = async () => {
    try {
      const response = await gamificationAPI.getXP();
      setXp(response.data);
    } catch (error) {
      console.error('Error loading XP:', error);
    }
  };

  const clearChat = async () => {
    if (!window.confirm('Вы уверены, что хотите очистить чат? Все сообщения будут удалены.')) {
      return;
    }

    try {
      await chatAPI.clearChat();
      setMessages([]);
      toast.success('Чат очищен');
    } catch (error) {
      toast.error('Ошибка при очистке чата');
      console.error('Error clearing chat:', error);
    }
  };

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!inputMessage.trim() || sending) return;

    const messageText = inputMessage.trim();
    setInputMessage('');
    setSending(true);

    const userMsg = {
      id: `temp-${Date.now()}`,
      role: 'user',
      content: messageText,
      created_at: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, userMsg]);

    try {
      const response = await chatAPI.sendMessage({ content: messageText });
      const { message, user_message, user_xp, level_up } = response.data;

      await loadMessages();

      if (user_xp !== undefined) {
        setXp(prev => ({ ...prev, total_xp: user_xp }));
        await loadXP();
      }

      if (level_up) {
        const newLevel = xp.current_level + 1;
        toast.success(`🎉 Поздравляем! Вы достигли уровня ${newLevel}!`);
      } else if (message.xp_awarded && parseInt(message.xp_awarded) > 0) {
        toast.success(`+${message.xp_awarded} XP`);
      }
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Ошибка отправки сообщения');
      setMessages((prev) => prev.filter(m => !m.id.startsWith('temp')));
    } finally {
      setSending(false);
    }
  };

  return (
    <div className="flex flex-col h-full">
      <div className="bg-white border-b px-6 py-3 flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <div className="flex items-center space-x-2">
            <TrophyIcon className="h-6 w-6 text-yellow-500" />
            <span className="font-semibold text-gray-700">
              Уровень {xp.current_level}
            </span>
          </div>
          <div className="flex items-center space-x-2 text-sm text-gray-600">
            <span>{xp.total_xp} XP</span>
          </div>
        </div>
        <div className="flex items-center space-x-4">
          <div className="w-64 bg-gray-200 rounded-full h-2">
            <div
              className="bg-bereke-blue h-2 rounded-full transition-all"
              style={{ width: `${xp.level_progress_percent}%` }}
            />
          </div>
          <button
            onClick={clearChat}
            className="flex items-center space-x-2 px-3 py-1.5 text-sm text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors"
            title="Очистить чат"
          >
            <TrashIcon className="h-5 w-5" />
            <span>Очистить</span>
          </button>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gray-50">
        {messages.length === 0 && (
          <div className="text-center text-gray-500 mt-20">
            <p className="text-lg">Начните общение с Bereke Mentor</p>
            <p className="text-sm mt-2">Задайте любой вопрос или просто поздоровайтесь</p>
          </div>
        )}
        
        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-3xl rounded-lg px-4 py-2 ${
                message.role === 'user'
                  ? 'bg-bereke-blue text-white'
                  : 'bg-white text-gray-800 shadow'
              }`}
            >
              <p className="whitespace-pre-wrap">{message.content}</p>
            </div>
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>

      <form onSubmit={sendMessage} className="bg-white border-t p-4">
        <div className="flex space-x-2">
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            placeholder="Напишите сообщение..."
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-bereke-blue focus:border-transparent"
            disabled={sending}
          />
          <button
            type="submit"
            disabled={sending || !inputMessage.trim()}
            className="px-6 py-2 bg-bereke-blue text-white rounded-lg hover:bg-bereke-dark disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2"
          >
            <PaperAirplaneIcon className="h-5 w-5" />
            <span>{sending ? 'Отправка...' : 'Отправить'}</span>
          </button>
        </div>
      </form>
    </div>
  );
};

export default Chat;
