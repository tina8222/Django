from django.shortcuts import render , get_object_or_404
from .models import  Question
from django.http import HttpResponseRedirect
from django.urls import reverse
# Create your views here.


def index(request):
    questions = Question.objects.all()
    return render(request,'polls/index.html',{'questions': questions})



def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'polls/detail.html', {'question': question})



def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    selected_choice = question.choices.get(pk=request.POST['choice'])
    selected_choice.votes += 1
    selected_choice.save()

    return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))

def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'polls/results.html', {'question': question})

