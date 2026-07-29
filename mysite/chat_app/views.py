from .serilizer import (UserProfileListSerializer,UserProfileDetailSerializer,HashtagSerializer,CityListSerializer,CityDetailSerializer,PostListSerializer,PostDetailSerializer,
                        PostImageSerializer,
                        PostVideoSerializer,StoryListSerializer,StoryDetailSerializer,
                        StoryMarkSerializer,FollowingSerializer,GroupListSerializer,GroupDetailSerializer,
                        ChatGroupListSerializer,ChatGroupDetailSerializer,PersonalListChatSerializer,PersonalDetailChatSerializer,FavoriteListSerializer,FavoriteDetailSerializer,HistoriesSerializer)
from .models import (UserProfile,
                     HashTag,City,Post,PostImage,PostVideo,Story,StoryMark,Favorite,
                     Following,Group,ChatGroup,PersonalChat,Histories)
from rest_framework import viewsets,generics
from rest_framework.filters import OrderingFilter,SearchFilter
from.pagination import PostPagination
from rest_framework import permissions
from .permission import IsGroupMember,IsPostOwnerOrReadOnly,IsOwner,IsParticipant,IsSelfOrReadOnly,IsGroupMemberOrReadOnly,IsOwnerOrReadOnly

class UserProfileListViewSet(generics.ListCreateAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer
    filter_backends = [SearchFilter]
    search_fields=['username']
    permission_classes = [IsSelfOrReadOnly]
class UserProfileDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer
    permission_classes = [IsSelfOrReadOnly]
class HashTagViewSet(viewsets.ModelViewSet):
    queryset = HashTag.objects.all()
    serializer_class = HashtagSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class CityListViewSet(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer
    filter_backends = [SearchFilter]
    search_fields=['city_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class CityDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class PostListViewSet(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    filter_backends = [SearchFilter]
    search_fields=['user__username','hashtag__hashtag_name','text']
    ordering_fields=['created_at']
    pagination_class = PostPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class PostDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer
    permission_classes = [IsOwnerOrReadOnly]
class PostImageViewSet(viewsets.ModelViewSet):
    queryset = PostImage.objects.all()
    serializer_class = PostImageSerializer
    permission_classes = [IsPostOwnerOrReadOnly]
class PostVideoViewSet(viewsets.ModelViewSet):
    queryset = PostVideo.objects.all()
    serializer_class = PostVideoSerializer
    permission_classes = [IsPostOwnerOrReadOnly]
class StoryListViewSet(generics.ListCreateAPIView):
    queryset = Story.objects.all()
    serializer_class = StoryListSerializer
    filter_backends = [SearchFilter]
    search_fields=['user__username','text']
    ordering_fields=['created_at']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
class StoryDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Story.objects.all()
    serializer_class = StoryDetailSerializer
    permission_classes = [IsOwnerOrReadOnly]
class StoryMarkViewSet(viewsets.ModelViewSet):
    queryset = StoryMark.objects.all()
    serializer_class = StoryMarkSerializer
    permission_classes = [IsOwner]
class FollowingViewSet(viewsets.ModelViewSet):
    queryset = Following.objects.all()
    serializer_class = FollowingSerializer
    permission_classes = [IsOwner]
class GroupListViewSet(generics.ListCreateAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupListSerializer
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields=['group_name']
    permission_classes = [IsGroupMember]
class GroupDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupDetailSerializer
    permission_classes = [IsGroupMember]
class HistoriesViewSet(viewsets.ModelViewSet):
    queryset = Histories.objects.all()
    serializer_class = HistoriesSerializer
    permission_classes = [IsOwner]
class ChatListGroupViewSet(generics.ListCreateAPIView):
    queryset = ChatGroup.objects.all()
    serializer_class = ChatGroupListSerializer
    filter_backends = [SearchFilter,OrderingFilter]
    search_fields=['group__group_name']
    ordering_fields=['created_at']
    permission_classes = [IsGroupMemberOrReadOnly]
class ChatDetailGroupViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = ChatGroup.objects.all()
    serializer_class = ChatGroupDetailSerializer
    permission_classes = [IsGroupMemberOrReadOnly]
class PersonalChatListViewSet(generics.ListCreateAPIView):
    queryset = PersonalChat.objects.all()
    serializer_class = PersonalListChatSerializer
    permission_classes = [IsParticipant]
class PersonalChatDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = PersonalChat.objects.all()
    serializer_class = PersonalDetailChatSerializer
    permission_classes = [IsParticipant]
class FavoriteListViewSet(generics.ListCreateAPIView):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteListSerializer
    filter_backends = [SearchFilter,OrderingFilter]
    filter_fields=['user__username']
    ordering_fields=['created_at']
    permission_classes = [IsOwner]
class FavoriteDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteDetailSerializer
    permission_classes = [IsOwner]