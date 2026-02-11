from rest_framework.views import APIView
from rest_framework.response import Response
import openai


class AIAnalyzeView(APIView):
    def post(self, request):
        user_input = request.data.get('query')  # Айдоочунун сөзү

        # OpenAI сурамы (Ачкычыңды өзүнчө сакта)
        # response = openai.ChatCompletion.create(...)

        # Азырынча тесттик жооп:
        result = {
            "diagnosis": "AI диагностика жыйынтыгы: Тормоздук системаны текшериңиз",
            "danger_level": "high",
            "recommended_action": "СТОго барыңыз"
        }
        return Response(result)