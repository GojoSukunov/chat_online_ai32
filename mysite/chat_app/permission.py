from rest_framework.permissions import BasePermission, SAFE_METHODS
class IsOwnerOrReadOnly(BasePermission):
    # """
    # Для Post, Story: читать могут все (в т.ч. анонимы),
    # редактировать/удалять — только автор.
    # """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.user == request.user
class IsOwner(BasePermission):
    # """
    # Для Favorite, StoryMark, Histories, Following:
    # объект виден/редактируется только его владельцем.
    # Полностью закрыто от анонимов.
    # """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user
class IsPostOwnerOrReadOnly(BasePermission):
    # """
    # Для PostVideo, PostImage: доступ к вложениям
    # зависит от владельца связанного Post.
    # """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.post.user == request.user

class IsParticipant(BasePermission):
    # """
    # Для PersonalChat: доступ только для user_1 или user_2.
    # """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return request.user in (obj.user_1, obj.user_2)


class IsGroupMemberOrReadOnly(BasePermission):
    # """
    # Для ChatGroup: доступ только для участников группы (Group.members).
    # """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return request.user in obj.group.members.all()


class IsGroupMember(BasePermission):
    # """
    # Для Group: изменять группу может только её участник
    # (например, чтобы редактировать название/аватар).
    # Если нужен именно "создатель/админ группы" — потребуется
    # добавить в модель Group отдельное поле owner/admin.
    # """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user in obj.members.all()

class IsSelfOrReadOnly(BasePermission):
    # """
    # Для UserProfile: список/детали профиля видят все,
    # редактировать может только сам пользователь.
    # """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj == request.user