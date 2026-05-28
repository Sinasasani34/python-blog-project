from django.shortcuts import render, get_object_or_404, redirect
from .models import Topic
from .forms import TopicForm, EntryForm

# Create your views here.


def index(request):
    return render(request, "learning_logs/index.html")


# def topics(request, topic_id):
#     topic = get_object_or_404(Topic, id=topic_id)
#     entries = topic.entry_set.order_by('-date_added')
#     context = {'topic': topic, 'entries': entries}
#     return render(request, 'learning_logs/topics.html', context)


def topics(request):
    all_topics = Topic.objects.order_by("date_added")
    context = {"topics": all_topics}
    return render(request, "learning_logs/topics.html", context)


def topic_detail(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    entries = topic.entry_set.order_by("-date_added")

    context = {
        "topic": topic,
        "entries": entries,
    }
    return render(request, "learning_logs/topic_detail.html", context)


def new_topic(request):
    # add a new topic
    if request.method != "POST":
        # No data submited
        form = TopicForm()
    else:
        # Post data submitted
        form = TopicForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect("learning_logs:topics")

    context = {"form": form}
    return render(request, "learning_logs/new_topic.html", context)


def new_entry(request, topic_id):
    topic = Topic.objects.get(id=topic_id)

    if request.method != "POST":
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect("learning_logs:topic", topic_id=topic_id)
        else:
            context = {"topic": topic, "form": form}
            return render(request, "learning_logs/new_entry.html", context)

    context = {"topic": topic, "form": form}
    return render(request, "learning_logs/new_entry.html", context)


def topic_detail(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.all()  # فرض می‌کنیم رابطه با Entry داریم

    context = {"topic": topic, "entries": entries}
    return render(request, "learning_logs/topic_detail.html", context)


def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.all()

    context = {"topic": topic, "entries": entries}
    return render(request, "learning_logs/topic.html", context)
