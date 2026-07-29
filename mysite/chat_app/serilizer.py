from rest_framework import serializers
from .models import (UserProfile,
                     HashTag,City,Post,PostImage,PostVideo,Story,StoryMark,Favorite,
                     Following,Group,ChatGroup,PersonalChat,Histories)

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields=['id','username']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model=UserProfile
        fields='__all__'
class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model=HashTag
        fields='__all__'
class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model=City
        fields=['id','city_name']
class CityDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model=City
        fields='__all__'
class PostListSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    hashtag=HashtagSerializer(read_only=True,many=True)
    city=CityListSerializer(read_only=True,many=True)
    class Meta:
        model=Post
        fields=['id','created_at','user','hashtag','city']
class PostDetailSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    hashtag=HashtagSerializer(read_only=True,many=True)
    city=CityListSerializer(read_only=True,many=True)
    class Meta:
        model=Post
        fields=['id','text','video','image','created_at','user','hashtag','city']
class PostImageSerializer(serializers.ModelSerializer):
    class Meta:
        model=PostImage
        fields='__all__'
class PostVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model=PostVideo
        fields='__all__'
class StoryListSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    class Meta:
        model=Story
        fields=['id','created_at','user']
class StoryDetailSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    class Meta:
        model=Story
        fields=['id','image','video','text','created_at','user']
class StoryMarkSerializer(serializers.ModelSerializer):
    story=StoryListSerializer()
    user=UserProfileListSerializer()
    class Meta:
        model=StoryMark
        fields=['id','story','user']

class HistoriesSerializer(serializers.ModelSerializer):
    story=StoryListSerializer()
    class Meta:
        model=Histories
        fields=['id','story']
class FavoriteListSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    post=PostListSerializer()
    class Meta:
        model=Favorite
        fields=['id','user','post']

class FavoriteDetailSerializer(serializers.ModelSerializer):
    user=UserProfileDetailSerializer()
    post=PostDetailSerializer()
    class Meta:
        model=Favorite
        fields='__all__'
class FollowingSerializer(serializers.ModelSerializer):
    follower=UserProfileListSerializer()
    following=UserProfileListSerializer()
    class Meta:
        model=Following
        fields=['id','follower','following']
class GroupListSerializer(serializers.ModelSerializer):
    class Meta:
        model=Group
        fields=['id','group_name']
class GroupDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model=Group
        fields='__all__'
class ChatGroupListSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    group=GroupListSerializer()
    class Meta:
        model=ChatGroup
        fields=['id','created_at','user','group']
class ChatGroupDetailSerializer(serializers.ModelSerializer):
    user=UserProfileListSerializer()
    group=GroupListSerializer()
    class Meta:
        model=ChatGroup
        fields=['id','text','image','video','voice','created_at','user','group']
class PersonalListChatSerializer(serializers.ModelSerializer):
    user_1=UserProfileListSerializer()
    user_2=UserProfileListSerializer()
    class Meta:
        model=PersonalChat
        fields=['id','created_at','user_1','user_2']
class PersonalDetailChatSerializer(serializers.ModelSerializer):
    user_1=UserProfileListSerializer()
    user_2=UserProfileListSerializer()
    class Meta:
        model=PersonalChat
        fields=['id','text','image','video','voice','created_at','user_1','user_2']

