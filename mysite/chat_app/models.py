from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator

from phonenumber_field.modelfields import  PhoneNumberField


class UserProfile(AbstractUser):
    phone_number=PhoneNumberField(region='KG',default='+996')
    age=models.PositiveSmallIntegerField(default=0,null=True,blank=True,validators=[MinValueValidator(16)])
    bio=models.TextField(null=True,blank=True)
    profile_image=models.ImageField(upload_to='profile_image/',null=True,blank=True)
    def __str__(self):
        return self.username
class HashTag(models.Model):
    hashtag_name=models.CharField(max_length=32)
    def __str__(self):
        return self.hashtag_name
class City(models.Model):
    city_name=models.CharField(max_length=32)
    city_url=models.URLField()
    def __str__(self):
        return self.city_name

class Post(models.Model):
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    hashtag=models.ManyToManyField(HashTag,blank=True)
    city=models.ManyToManyField(City,blank=True)
    text=models.TextField(null=True,blank=True)
    video=models.FileField(upload_to='video_post/',null=True,blank=True)
    image=models.ImageField(upload_to='image_post/',null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}'

class PostVideo(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE)
    video=models.FileField(upload_to='post_videos/',null=True,blank=True)
    def __str__(self):
        return f'{self.post}'

class PostImage(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='image_posts/',null=True,blank=True)
    def __str__(self):
        return f'{self.post}'
class Story(models.Model):
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='image_story/',null=True,blank=True)
    video=models.FileField(upload_to='video_story/',null=True,blank=True)
    text=models.TextField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.user}'
class StoryMark(models.Model):
    story=models.ForeignKey(Story,on_delete=models.CASCADE)
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.story}'
class Histories(models.Model):
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    story=models.ForeignKey(Story,on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.user}:{self.story}'
class Following(models.Model):
    follower=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='follower')
    following=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='following')
    def __str__(self):
        return f'{self.follower}:{self.follower}'
class Favorite(models.Model):
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    post=models.ForeignKey(Post,on_delete=models.CASCADE)
    like=models.BooleanField(default=False)
    def __str__(self):
        return f'{self.user}'
class Group(models.Model):
    group_name=models.CharField(max_length=32)
    group_image=models.ImageField(upload_to='group_image/',null=True,blank=True)
    members = models.ManyToManyField(UserProfile)
    def __str__(self):
        return self.group_name
class ChatGroup(models.Model):
   user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
   group=models.ForeignKey(Group,on_delete=models.CASCADE)
   text=models.TextField(null=True,blank=True)
   image = models.ImageField(upload_to='PersonalChat_image/', null=True, blank=True)
   video = models.FileField(upload_to='PersonalChat_video/', null=True, blank=True)
   voice = models.FileField(upload_to='PersonalChat_voice/', null=True, blank=True)
   created_at=models.DateTimeField(auto_now_add=True)
   def __str__(self):
       return f'{self.user}:{self.group}'

class PersonalChat(models.Model):
    user_1=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='user_1')
    user_2=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='user_2')
    text=models.TextField(null=True,blank=True)
    image=models.ImageField(upload_to='PersonalChat_image/',null=True,blank=True)
    video=models.FileField(upload_to='PersonalChat_video/',null=True,blank=True)
    voice=models.FileField(upload_to='PersonalChat_voice/',null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.user_1}:{self.user_2}'

