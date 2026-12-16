from django.urls import path

from . import views

urlpatterns=[path("",views.dashboard,name="dashboard"),path("api/sessions/new/",views.new_session,name="new_session"),path("api/chat/",views.chat,name="chat"),path("api/approvals/<int:action_id>/",views.approve_action,name="approve_action")]
