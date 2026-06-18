from django.shortcuts import render

import random

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import OTP
from accounts.models import User


class SendOTPView(APIView):

    def post(self, request):

        phone = request.data.get('phone_number')

        otp = random.randint(1000, 9999)

        OTP.objects.create(phone_number=phone, otp=otp)

        print("OTP:", otp)

        return Response({"message": "OTP sent successfully"})
    




class VerifyOTPView(APIView):

    def post(self, request):

        phone = request.data.get('phone_number')

        otp = request.data.get('otp')

        otp_obj = OTP.objects.filter(
            phone_number=phone,
            otp=otp,
            is_verified=False
        ).last()

        if not otp_obj:
            return Response({
                "error": "Invalid OTP"
            })

        otp_obj.is_verified = True
        otp_obj.save()

        user, created = User.objects.get_or_create(
            phone_number=phone
        )

        refresh = RefreshToken.for_user(user)

        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token)
        })
