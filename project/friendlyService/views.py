from django.http import HttpResponse, HttpRequest

def get_friendly_answer(request: HttpRequest):
    if request.method == 'GET':
        name = request.GET.get('name', 'Аноним')
        message = request.GET.get('message', 'Давай дружить')
        
        response_text = f"Hello {name}! {message}!"
        return HttpResponse(response_text)
    
    return HttpResponse("Этот эндпоинт поддерживает только GET-запросы.")