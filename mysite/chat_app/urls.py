from .views import (UserProfileListViewSet,UserProfileDetailViewSet,
                    HashTagViewSet,CityListViewSet,CityDetailViewSet,PostListViewSet,PostDetailViewSet,PostImageViewSet,PostVideoViewSet,
                    StoryListViewSet,StoryDetailViewSet,StoryMarkViewSet,HistoriesViewSet,GroupListViewSet,GroupDetailViewSet,ChatListGroupViewSet,ChatDetailGroupViewSet,
                    PersonalChatListViewSet,PersonalChatDetailViewSet,FavoriteListViewSet,FavoriteDetailViewSet,FollowingViewSet)
from rest_framework import routers
from django.urls import include,path

router=routers.DefaultRouter()

router.register('hashtag',HashTagViewSet,basename='hashtag')
router.register('post_image',PostImageViewSet,basename='post-image')
router.register('post_video',PostVideoViewSet,basename='post-video')
router.register('story_mark',StoryMarkViewSet,basename='story-mark')
router.register('histories',HistoriesViewSet,basename='histories')
router.register('following',FollowingViewSet,basename='following')


urlpatterns=[
    path('',include(router.urls)),
    path('user_list/',UserProfileListViewSet.as_view(),name='user-list'),
    path('user_detail/<int:pk>/',UserProfileDetailViewSet.as_view(),name='user-detail'),
    path('city_list/',CityListViewSet.as_view(),name='city-list'),
    path('city_detail/<int:pk>/',CityDetailViewSet.as_view(),name='city-detail'),
    path('post_list/',PostListViewSet.as_view(),name='post-list'),
    path('post_detail/<int:pk>/',PostDetailViewSet.as_view(),name='post-detail'),
    path('story_list/',StoryListViewSet.as_view(),name='story-list'),
    path('story_detail/<int:pk>/',StoryDetailViewSet.as_view(),name='story-detail'),
    path('group_list/',GroupListViewSet.as_view(),name='group-list'),
    path('group_detail/<int:pk>/',GroupDetailViewSet.as_view(),name='group-detail'),
    path('chat_group_list/',ChatListGroupViewSet.as_view(),name='chat-group-list'),
    path('chat_group_detail/<int:pk>/',ChatDetailGroupViewSet.as_view(),name='chat-group-detail'),
    path('personal_chat_list/',PersonalChatListViewSet.as_view(),name='personal-chat-list'),
    path('personal_chat_detail/<int:pk>/',PersonalChatDetailViewSet.as_view(),name='personal-chat-detail'),
    path('favorite_list/',FavoriteListViewSet.as_view(),name='favorite-list'),
    path('favorite_detail/<int:pk>/',FavoriteDetailViewSet.as_view(),name='favorite-detail')
]