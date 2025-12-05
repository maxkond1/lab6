from rest_framework import viewsets, permissions, status, serializers
from rest_framework.response import Response
from rest_framework.decorators import action, api_view, permission_classes
from django.shortcuts import get_object_or_404
from django.db import models
from django.contrib.auth import get_user_model
from .models import Profile, Match, Message
from .serializers import (
    ProfileSerializer, MatchSerializer, MessageSerializer,
    UserRegisterSerializer, UserSerializer
)
from .permissions import IsOwnerOrReadOnly

User = get_user_model()

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register(request):
    """Эндпоинт для регистрации нового пользователя."""
    serializer = UserRegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def current_user(request):
    """Получить информацию о текущем пользователе и его профиле."""
    profile = getattr(request.user, 'profile', None)
    if profile:
        serializer = ProfileSerializer(profile)
        return Response(serializer.data)
    return Response({'detail': 'Профиль не найден'}, status=status.HTTP_404_NOT_FOUND)

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.select_related('user').all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_object(self):
        """Переопределить для получения профиля по username из URL."""
        if self.basename == 'profile' and 'pk' in self.kwargs:
            try:
                pk = self.kwargs['pk']
                # Если pk - это число, искать по ID, иначе по username
                if pk.isdigit():
                    return Profile.objects.select_related('user').get(id=pk)
                else:
                    return Profile.objects.select_related('user').get(user__username=pk)
            except Profile.DoesNotExist:
                raise serializers.ValidationError('Профиль не найден.')
        return super().get_object()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        qs = super().get_queryset()
        username = self.request.query_params.get('username')
        if username:
            qs = qs.filter(user__username__icontains=username)
        return qs

    def update(self, request, *args, **kwargs):
        """Проверить разрешения перед обновлением."""
        obj = self.get_object()
        self.check_object_permissions(request, obj)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """Проверить разрешения перед удалением."""
        obj = self.get_object()
        self.check_object_permissions(request, obj)
        return super().destroy(request, *args, **kwargs)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        """Лайкнуть (создать матч) профиль."""
        profile = self.get_object()
        user_profile = getattr(request.user, 'profile', None)
        
        if not user_profile:
            return Response({'detail': 'Ваш профиль не найден.'}, status=status.HTTP_400_BAD_REQUEST)
        
        if profile.id == user_profile.id:
            return Response({'detail': 'Нельзя лайкнуть свой профиль.'}, status=status.HTTP_400_BAD_REQUEST)
        
        match, created = Match.objects.get_or_create(from_profile=user_profile, to_profile=profile)
        
        # Проверить взаимный матч
        reverse_match = Match.objects.filter(from_profile=profile, to_profile=user_profile).first()
        if reverse_match:
            match.is_mutual = True
            reverse_match.is_mutual = True
            match.save()
            reverse_match.save()
            return Response({'detail': 'Взаимный матч!', 'is_mutual': True}, status=status.HTTP_200_OK)
        
        if created:
            return Response({'detail': 'Матч создан.'}, status=status.HTTP_201_CREATED)
        return Response({'detail': 'Матч уже существует.'}, status=status.HTTP_400_BAD_REQUEST)

class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.select_related('from_profile', 'to_profile').all()
    serializer_class = MatchSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        profile = getattr(self.request.user, 'profile', None)
        if profile is None:
            raise serializers.ValidationError('Профиль не найден.')
        serializer.save(from_profile=profile)

    def get_queryset(self):
        profile = getattr(self.request.user, 'profile', None)
        if profile is None:
            return Match.objects.none()
        return self.queryset.filter(models.Q(from_profile=profile) | models.Q(to_profile=profile))

    @action(detail=False, methods=['get'])
    def mutual(self, request):
        """Получить все взаимные матчи."""
        profile = getattr(request.user, 'profile', None)
        if not profile:
            return Response([], status=status.HTTP_200_OK)
        
        matches = self.get_queryset().filter(is_mutual=True)
        serializer = self.get_serializer(matches, many=True)
        return Response(serializer.data)

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.select_related('sender', 'receiver').all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        sender = getattr(self.request.user, 'profile', None)
        if sender is None:
            raise serializers.ValidationError('Профиль не найден.')
        serializer.save(sender=sender)

    def get_queryset(self):
        profile = getattr(self.request.user, 'profile', None)
        if profile is None:
            return Message.objects.none()
        return self.queryset.filter(models.Q(sender=profile) | models.Q(receiver=profile)).order_by('-sent_at')

    @action(detail=False, methods=['get'])
    def inbox(self, request):
        """Получить входящие сообщения."""
        profile = getattr(request.user, 'profile', None)
        if not profile:
            return Response([], status=status.HTTP_200_OK)
        
        messages = self.get_queryset().filter(receiver=profile, read=False).order_by('-sent_at')
        serializer = self.get_serializer(messages, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Отметить сообщение как прочитанное."""
        message = self.get_object()
        message.read = True
        message.save()
        serializer = self.get_serializer(message)
        return Response(serializer.data)
