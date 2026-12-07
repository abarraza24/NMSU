"""Used for defining URL patters for learning_logs."""

from django.urls import path

from . import views


app_name = 'learning_logs'


urlpatterns = [
    #Home page
    path('', views.index, name='index'),
    # Page that shows all topics
    path('topics/', views.topics, name='topics'),
    #Detail page for a single topic
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    #page for adding a new topic
    path('new_topic/', views.new_topic, name='new_topic'),
    # Page for adding a new entry.
    path('new_entry/<int:topic_id>', views.new_entry, name='new_entry'),
    # Page for editing an entry
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    # Testing 500 page
    #path('test-500/', views.test_500, name='test_500'),
]
