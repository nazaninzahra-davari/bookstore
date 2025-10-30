from rest_framework import serializers
from users.models import Profile, MainUser, Address


class AddressSerializer(serializers.ModelSerializer):

    class Meta:
        model = Address
        fields = "__all__"


class MainUserSerializer(serializers.ModelSerializer):

    def to_representation(self, instance):
        result = super().to_representation(instance)
        result['full_name'] = instance.first_name + " " + instance.last_name
        return result

    class Meta:
        model = MainUser
        fields = ["username", "phone_number"]


class ProfileSerializer(serializers.ModelSerializer):
    #user = serializers.CharField(source="user.phone_number")
    #user = serializers.SerializerMethodField()

    def get_user(self, obj):
        return "+98" + obj.user.phone_number


    def to_representation(self, instance):
        result = super().to_representation(instance)
        result['user'] = "+98" + instance.user.phone_number
        result['arman'] = "molaie"
        return result

    class Meta:
        model = Profile
        fields = ["national_code",  "user"]



