from django.shortcuts import render

TASKS = [
    {
    'Titulo' : 'Tarefa',
    'Descricao' : 'O que deseja de criar tarefa:',
    'Horario' : 'horario:',
    'Semana' : 'Dia:'
    }
]


def index(request):
    title_page = "Agenda"
    return render(request, 'blog/index.Django-html', {'tasks' : TASKS, 'title_page' :title_page})
