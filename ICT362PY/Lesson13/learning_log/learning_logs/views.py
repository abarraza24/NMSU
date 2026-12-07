from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Topic, Entry
from .forms import TopicForm, EntryForm


def check_topic_owner(topic, user):
    """Make sure the topic belings to the current user."""
    if topic.owner != user:
          raise Http404
      
      
# Create your views here.
def index(request):
    """Home Page for Learning Log."""

    context = {}

    if request.user.is_authenticated:
        # Get the user's most recent entries.
        recent_entries = list(
            Entry.objects
            .filter(topic__owner=request.user)
            .select_related('topic')
            .order_by('-date_added')[:6]
        )

        # Find up to 3 different topics from those recent entries.
        recent_topics = []
        topic_ids = set()

        for entry in recent_entries:
            if entry.topic_id not in topic_ids:
                recent_topics.append(entry.topic)
                topic_ids.add(entry.topic_id)

            if len(recent_topics) == 3:
                break

        # If there are fewer than 3 active topics,
        # fill the remaining spots with recently created topics.
        if len(recent_topics) < 3:
            remaining_topics = (
                Topic.objects
                .filter(owner=request.user)
                .exclude(id__in=topic_ids)
                .order_by('-date_added')
                [:3 - len(recent_topics)]
            )

            recent_topics.extend(remaining_topics)

        context = {'recent_topics': recent_topics,'recent_entries': recent_entries,}

    return render(request, 'learning_logs/index.html', context)

@login_required
def topics(request):
    """Show all topics"""
    
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """Show a single topic."""

    topic = get_object_or_404(Topic, id=topic_id)
    # Make sure the topic belongs to the current user
    check_topic_owner(topic, request.user)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}

    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """Add a new topic"""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = TopicForm()
        
    else:
        # POST data submitted; process data.
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user  
            new_topic.save()
            return redirect('learning_logs:topics')
        
    # Display a blank or invalid form
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """Adding a new entry"""
    topic = get_object_or_404(Topic, id=topic_id)
    check_topic_owner(topic, request.user)
    
    if request.method !='POST':
        # No data submitted, creates a blank form
        form = EntryForm()
    else:
        # POST data submitted and processed
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)
        
    
    # Display a blannk or invalid form
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """Edit an existing entry"""
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    check_topic_owner(topic, request.user)
    if request.method != 'POST':
        # Initial request: pre-fill form with the current entry.
        form = EntryForm(instance=entry)
    else:
        # POST data submitted, process data.
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)
        
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)
    
    
#def test_500(request):
   # """Temp test the custom 500 page."""
    #raise Exception("Testing custom 500 page")