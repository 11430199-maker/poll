from django.urls import path
from .views import poll_list, PollList, PollView

urlpatterns = [
    # path("", poll_list),
    path("", PollList.as_view(), name="pl"),
    path("<int:pk>/", PollList.as_view(), name="pv"),
    path("vote/<int:oid>/", PollList.as_view(), name="vote"),
]
