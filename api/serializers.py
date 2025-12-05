from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile, Match, Message

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')
        read_only_fields = ('id',)

class UserRegisterSerializer(serializers.ModelSerializer):
    """Сериализатор для регистрации нового пользователя."""
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'first_name', 'last_name')

    def validate(self, data):
        if data['password'] != data.pop('password2'):
            raise serializers.ValidationError('Пароли не совпадают.')
        return data

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Profile
        fields = ('id', 'user', 'username', 'bio', 'gender', 'age', 'location', 'created_at')
        read_only_fields = ('id', 'user', 'created_at')

class MatchSerializer(serializers.ModelSerializer):
    from_profile = ProfileSerializer(read_only=True)
    to_profile_username = serializers.CharField(source='to_profile.user.username', read_only=True)

    class Meta:
        model = Match
        fields = ('id', 'from_profile', 'to_profile', 'to_profile_username', 'is_mutual', 'created_at')
        read_only_fields = ('id', 'from_profile', 'is_mutual', 'created_at')

class MessageSerializer(serializers.ModelSerializer):
    sender = ProfileSerializer(read_only=True)
    sender_username = serializers.CharField(source='sender.user.username', read_only=True)
    receiver_username = serializers.CharField(source='receiver.user.username', read_only=True)

    class Meta:
        model = Message
        fields = ('id', 'sender', 'sender_username', 'receiver', 'receiver_username', 'content', 'sent_at', 'read')
        read_only_fields = ('id', 'sender', 'sent_at')
