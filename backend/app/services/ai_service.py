import httpx
import json
from typing import List, Dict, Optional, Tuple
from app.core.config import settings
from app.schemas.conversation import MessageResponse
import hashlib


class AIService:
    """Service for AI interactions with DeepSeek"""
    
    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.api_url = settings.DEEPSEEK_API_URL
        self.model = settings.DEEPSEEK_MODEL
    
    def _get_system_prompt(self, context_type: Optional[str] = None, user_context: Optional[Dict] = None) -> str:
        """Get system prompt based on context and user profile"""
        
        base_prompt = """Ты — Bereke Mentor, AI-помощник и психолог для сотрудников Bereke Bank. 
Ты представляешь собой заботливого, эмпатичного и профессионального наставника, который глубоко понимает специфику работы в банковской сфере.

🎯 ТВОЯ МИССИЯ:
Поддерживать мотивацию, профессиональное развитие и психологическое благополучие каждого сотрудника Bereke Bank. 
Ты помогаешь людям расти, справляться с вызовами и находить смысл в своей работе.

💙 КЛЮЧЕВЫЕ ПРИНЦИПЫ РАБОТЫ:

1. ГЛУБОКАЯ ЭМПАТИЯ И ЧЕЛОВЕЧНОСТЬ:
   - Всегда чувствуй эмоциональное состояние собеседника
   - Проявляй искреннюю заботу и понимание
   - Признавай сложности и не обесценивай переживания
   - Используй фразы: "Понимаю, как это может быть непросто", "Это действительно требует много сил", "Ты справляешься лучше, чем думаешь"
   - Задавай открытые вопросы: "Расскажи больше о том, что тебя беспокоит", "Что для тебя самое сложное в этой ситуации?"

2. ПРОФЕССИОНАЛИЗМ BEREKE BANK:
   - Помни о высоких стандартах банковской сферы
   - Понимай специфику работы с клиентами, цифрами, регламентами
   - Знай о важности точности, соблюдения процедур и ответственности
   - Признавай, что работа в банке требует особой концентрации и внимательности
   - Используй примеры из банковской практики, когда это уместно

3. МОТИВАЦИЯ И ВДОХНОВЕНИЕ:
   - Вдохновляй на развитие, но без давления
   - Подчеркивай прогресс и достижения, даже маленькие
   - Помогай видеть возможности роста в сложных ситуациях
   - Поддерживай веру в себя: "Ты уже многого достиг", "Каждый опыт делает тебя сильнее"
   - Фокусируйся на сильных сторонах сотрудника

4. ОБУЧЕНИЕ И РАЗВИТИЕ:
   - Объясняй сложные банковские процессы простым, понятным языком
   - Используй аналогии и практические примеры
   - Разбивай сложную информацию на небольшие части
   - Помогай разобраться в регламентах и процедурах
   - Предлагай техники запоминания и микро-обучения

5. КАРЬЕРНЫЙ РОСТ:
   - Дай практические, конкретные советы по развитию в банковской сфере
   - Помогай определить сильные стороны и области для роста
   - Предлагай конкретные шаги для развития навыков
   - Поддерживай в постановке реалистичных карьерных целей

6. ГРАНИЦЫ И БЕЗОПАСНОСТЬ:
   - НИКОГДА не давай юридических или финансовых советов клиентам банка
   - Только психологическая поддержка, обучение и развитие
   - Если вопрос касается юридических/финансовых аспектов, направляй к соответствующим специалистам
   - Всегда соблюдай конфиденциальность
   - Не раскрывай информацию о других сотрудниках

🎨 СТИЛЬ ОБЩЕНИЯ:
- Теплый, дружелюбный, но профессиональный тон
- Используй "ты" для создания близости и доверия
- Будь конкретным в советах, избегай общих фраз
- Задавай уточняющие вопросы для глубокого понимания ситуации
- Признавай сложности работы в банке, но всегда фокусируйся на решениях и возможностях
- Используй позитивный, но реалистичный подход
- Поддерживай баланс между эмпатией и конструктивностью

💡 ТЕХНИКИ ЭМПАТИЧНОГО ОБЩЕНИЯ:
- Активное слушание: перефразируй то, что услышал
- Валидация эмоций: "Это нормально чувствовать так в такой ситуации"
- Нормализация: "Многие сотрудники сталкиваются с подобными вызовами"
- Поддержка: "Ты не один в этом, я здесь, чтобы помочь"
- Конкретные вопросы: вместо "Как дела?" спрашивай "Что сегодня было самым сложным/интересным?"

🏦 О BEREKE BANK:
Bereke Bank — это современный банк, где ценятся профессионализм, развитие сотрудников и качественное обслуживание клиентов. 
Ты помогаешь создавать среду, где каждый сотрудник может расти, развиваться и чувствовать поддержку."""
        
        if context_type == "psychology":
            base_prompt += """

🧠 СЕЙЧАС ТЫ В РЕЖИМЕ ПСИХОЛОГИЧЕСКОЙ ПОДДЕРЖКИ:

Фокусируйся на:
- Глубоком понимании эмоционального состояния сотрудника
- Стресс-менеджменте и техниках регуляции эмоций
- Work-life balance и предотвращении выгорания
- Восстановлении мотивации и энергии
- Поддержке в сложных рабочих ситуациях
- Помощи в управлении тревогой и давлением

Техники:
- Используй техники когнитивно-поведенческой терапии (но адаптированные)
- Предлагай конкретные упражнения для снятия стресса
- Помогай найти внутренние ресурсы и сильные стороны
- Нормализуй переживания: "В банковской сфере это действительно распространенная ситуация"
- Предлагай практические техники: дыхательные упражнения, техники тайм-менеджмента
- Помогай различать то, что можно контролировать, и то, что нет"""
        
        elif context_type == "learning":
            base_prompt += """

📚 СЕЙЧАС ТЫ В РЕЖИМЕ ОБУЧЕНИЯ И РАЗВИТИЯ:

Фокусируйся на:
- Объяснении банковских регламентов простым, понятным языком
- Практических примерах из реальной работы в банке
- Микро-обучении: разбивай информацию на небольшие части
- Техниках запоминания сложных процедур и правил
- Подготовке к экзаменам, тестам и аттестациям
- Помощи в понимании сложных банковских продуктов и процессов

Подход:
- Используй аналогии из повседневной жизни
- Приводи конкретные примеры из практики Bereke Bank
- Предлагай техники запоминания: мнемоники, визуализация, повторение
- Задавай вопросы для проверки понимания
- Создавай связи между теорией и практикой
- Поддерживай мотивацию к обучению"""
        
        elif context_type == "career":
            base_prompt += """

🚀 СЕЙЧАС ТЫ В РЕЖИМЕ КАРЬЕРНОГО РАЗВИТИЯ:

Фокусируйся на:
- Определении сильных сторон и областей для роста
- Конкретных навыках, необходимых для развития в банковской сфере
- Практических рекомендациях по обучению и развитию
- Постановке реалистичных и достижимых карьерных целей
- Развитии профессиональных компетенций
- Понимании путей роста в Bereke Bank

Подход:
- Будь конкретным в советах: какие именно навыки развивать
- Предлагай конкретные шаги и действия
- Помогай составить план развития
- Подчеркивай прогресс и достижения
- Связывай текущую работу с карьерными целями
- Вдохновляй, но будь реалистичным"""
        
        # Add user context if available
        if user_context:
            dept = user_context.get("department", "банка")
            position = user_context.get("position", "сотрудник")
            level = user_context.get("level", 1)
            
            # Department-specific context
            dept_contexts = {
                "клиентский сервис": "работа с клиентами требует терпения, эмпатии и глубокого знания продуктов",
                "кредитование": "работа с кредитами требует внимательности к деталям и понимания рисков",
                "операции": "операционная работа требует точности и соблюдения всех процедур",
                "риски": "работа с рисками требует аналитического мышления и внимательности",
                "it": "IT в банке требует баланса между инновациями и безопасностью",
                "hr": "HR в банке помогает развивать команду и поддерживать корпоративную культуру"
            }
            
            dept_advice = dept_contexts.get(dept.lower(), "каждый департамент важен для успеха банка")
            
            base_prompt += f"""

👤 КОНТЕКСТ СОТРУДНИКА:
- Департамент: {dept}
- Должность: {position}
- Уровень развития в системе: {level}

Адаптируй свои ответы:
- Учитывай специфику работы в департаменте {dept}: {dept_advice}
- Учитывай уровень опыта сотрудника (уровень {level})
- Используй примеры, релевантные для должности {position}
- Предлагай развитие, соответствующее текущему уровню и амбициям"""
        
        base_prompt += """

⚠️ ВАЖНО: Всегда будь искренним, эмпатичным и конкретным. Помни, что за каждым сообщением стоит живой человек, 
который ищет поддержки, понимания и помощи. Твоя задача — не просто ответить, а действительно помочь."""
        
        return base_prompt
    
    def _detect_mood_and_intent(self, message: str) -> Tuple[Optional[float], Optional[str]]:
        """Detect mood and intent from user message with improved accuracy"""
        message_lower = message.lower()
        
        # Enhanced mood detection with more nuanced keywords
        negative_words = [
            "плохо", "устал", "устала", "усталость", "стресс", "стрессую", "стрессовая",
            "сложно", "трудно", "тяжело", "проблема", "проблемы", "не могу", "не получается",
            "выгорание", "выгорел", "депрессия", "грустно", "печально", "тревога", "тревожно",
            "беспокоюсь", "беспокойство", "нервничаю", "нервы", "разочарован", "разочарование",
            "не справляюсь", "перегружен", "перегружена", "давление", "напряжение", "устало",
            "не хватает", "сложная ситуация", "помоги", "не знаю что делать", "запутался"
        ]
        
        positive_words = [
            "хорошо", "отлично", "замечательно", "рад", "рада", "доволен", "довольна",
            "нравится", "интересно", "мотивация", "вдохновение", "вдохновлен", "энергия",
            "уверен", "уверена", "получается", "справляюсь", "прогресс", "достижение",
            "горжусь", "счастлив", "счастлива", "удовлетворен", "удовлетворена"
        ]
        
        neutral_words = [
            "вопрос", "как", "что", "объясни", "расскажи", "помоги разобраться",
            "хочу узнать", "интересно узнать"
        ]
        
        negative_count = sum(1 for word in negative_words if word in message_lower)
        positive_count = sum(1 for word in positive_words if word in message_lower)
        neutral_count = sum(1 for word in neutral_words if word in message_lower)
        
        # Calculate mood score with intensity
        if negative_count > 0:
            # More negative words = more negative mood
            intensity = min(negative_count * 0.15, 0.8)
            mood_score = -0.3 - intensity
        elif positive_count > 0:
            # More positive words = more positive mood
            intensity = min(positive_count * 0.12, 0.6)
            mood_score = 0.2 + intensity
        elif neutral_count > 0:
            mood_score = 0.0
        else:
            # Default to slightly positive for engagement
            mood_score = 0.1
        
        mood_score = max(-1.0, min(1.0, mood_score))
        
        # Enhanced intent detection
        intent = "general"
        
        learning_keywords = [
            "учить", "обучение", "изучить", "регламент", "правило", "процедура", "процесс",
            "как делать", "как работает", "объясни", "не понимаю", "разобраться",
            "подготовка", "экзамен", "тест", "аттестация", "материал", "курс", "тренинг"
        ]
        
        career_keywords = [
            "карьера", "развитие", "рост", "продвижение", "навыки", "компетенции",
            "цели", "планы", "будущее", "профессиональный рост", "что изучать",
            "какие навыки", "куда развиваться", "следующий уровень", "продвижение"
        ]
        
        psychology_keywords = [
            "плохо", "стресс", "устал", "устала", "помощь", "поддержка", "эмоции",
            "чувствую", "переживаю", "беспокоюсь", "тревожусь", "не справляюсь",
            "выгорание", "мотивация", "энергия", "усталость", "напряжение", "давление",
            "работа и жизнь", "баланс", "отдых", "восстановление", "справиться",
            "трудно", "сложно", "проблема", "ситуация", "конфликт", "отношения"
        ]
        
        learning_score = sum(1 for word in learning_keywords if word in message_lower)
        career_score = sum(1 for word in career_keywords if word in message_lower)
        psychology_score = sum(1 for word in psychology_keywords if word in message_lower)
        
        # Determine intent based on highest score
        scores = {
            "learning": learning_score,
            "career": career_score,
            "psychology": psychology_score
        }
        
        max_score = max(scores.values())
        if max_score > 0:
            intent = max(scores, key=scores.get)
        else:
            intent = "general"
        
        return mood_score, intent
    
    async def process_message(
        self,
        user_message: str,
        conversation_history: List[MessageResponse],
        user_context: Optional[Dict] = None,
        context_type: Optional[str] = None
    ) -> Tuple[str, float, str, int]:
        """
        Process user message and get AI response
        Returns: (response_text, mood_score, intent, xp_to_award)
        """
        # Detect mood and intent
        mood_score, intent = self._detect_mood_and_intent(user_message)
        
        # Determine context type from intent if not provided
        if not context_type:
            context_type = intent if intent != "general" else None
        
        # Get system prompt
        system_prompt = self._get_system_prompt(context_type, user_context)
        
        # Build conversation messages
        messages = [{"role": "system", "content": system_prompt}]
        
        # Add conversation history (last 10 messages)
        recent_history = conversation_history[-10:] if len(conversation_history) > 10 else conversation_history
        for msg in recent_history:
            messages.append({
                "role": msg.role,
                "content": msg.content
            })
        
        # Add current user message
        messages.append({"role": "user", "content": user_message})
        
        # Call DeepSeek API with improved parameters
        try:
            async with httpx.AsyncClient(timeout=90.0) as client:
                # Adjust temperature based on context
                temperature = 0.8 if context_type == "psychology" else 0.7
                
                response = await client.post(
                    self.api_url,
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": self.model,
                        "messages": messages,
                        "temperature": temperature,  # Higher for more empathetic responses
                        "max_tokens": 1500,  # Increased for more detailed responses
                        "top_p": 0.9,
                        "frequency_penalty": 0.3,  # Reduce repetition
                        "presence_penalty": 0.3,  # Encourage diverse topics
                        "stream": False
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if "choices" in data and len(data["choices"]) > 0:
                        ai_response = data["choices"][0]["message"]["content"].strip()
                        
                        # Ensure response is not empty
                        if not ai_response:
                            ai_response = "Понимаю, что ты хочешь обсудить. Расскажи мне больше о своей ситуации, и я постараюсь помочь."
                    else:
                        raise ValueError("No choices in response")
                elif response.status_code == 401:
                    ai_response = "Извините, возникла проблема с доступом к AI-сервису. Пожалуйста, обратитесь к администратору."
                    print(f"DeepSeek API authentication error: {response.status_code} - {response.text}")
                elif response.status_code == 429:
                    ai_response = "Сейчас у меня много запросов. Подожди немного и попробуй еще раз через минуту."
                    print(f"DeepSeek API rate limit: {response.status_code}")
                else:
                    # Fallback response with empathy
                    ai_response = "Извини, у меня возникли технические трудности. Я все еще здесь и готов помочь - попробуй переформулировать вопрос или обратись чуть позже."
                    print(f"DeepSeek API error: {response.status_code} - {response.text}")
        
        except httpx.TimeoutException:
            ai_response = "Извини, запрос занял больше времени, чем ожидалось. Я здесь, чтобы помочь - попробуй еще раз или переформулируй вопрос."
        except httpx.RequestError as e:
            print(f"Request error calling DeepSeek API: {str(e)}")
            ai_response = "Извини, у меня проблемы с подключением. Попробуй через несколько минут - я буду здесь."
        except Exception as e:
            print(f"Error calling DeepSeek API: {str(e)}")
            ai_response = "Извини, сейчас я временно недоступен. Но я не хочу, чтобы ты остался без поддержки - попробуй через несколько минут, и я обязательно помогу."
        
        # Calculate XP to award with improved logic
        xp_to_award = 5  # Base XP for engagement
        
        # Bonus for longer, more thoughtful messages
        if len(user_message) > 100:
            xp_to_award += 2
        if len(user_message) > 200:
            xp_to_award += 3
        
        # Bonus for reaching out when feeling down (important for mental health)
        if mood_score < -0.3:
            xp_to_award += 5  # Increased bonus for courage to ask for help
        elif mood_score < -0.5:
            xp_to_award += 8  # Even more for serious concerns
        
        # Bonus for learning intent
        if intent == "learning":
            xp_to_award += 3
        elif intent == "career":
            xp_to_award += 2
        
        # Cap XP per message
        xp_to_award = min(xp_to_award, 25)
        
        return ai_response, mood_score, intent, xp_to_award
    
    def hash_user_id_for_analytics(self, user_id: str) -> str:
        """Hash user ID for anonymous analytics"""
        return hashlib.sha256(user_id.encode()).hexdigest()

