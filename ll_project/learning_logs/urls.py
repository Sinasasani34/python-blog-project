from django.urls import path
from . import views

app_name = "learning_logs"

urlpatterns = [
    # Home page
    path("", views.index, name="index"),
    # Page that shows all topics.
    path("topics/", views.topics, name="topics"),
    # Page that shows a single topic and its entries.
    path("topics/<int:topic_id>/", views.topic_detail, name="topic_detail"),
    path("new_topic/", views.new_topic, name="new_topic"),
    # path("new_entry/<int:topic_id>/", views.new_entry, name="new_entry"),
    path("topics/<int:topic_id>/", views.topic_detail, name="topic_detail"),
    path("new_entry/<int:topic_id>/", views.new_entry, name="new_entry"),
    path("topics/<int:topic_id>/", views.topic, name="topic"),
    path("edit_entry/<int:entry_id>/", views.edit_entry, name="edit_entry")
]
