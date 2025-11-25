from django.shortcuts import render
from django.contrib.auth import authenticate 

from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework_simplejwt.tokens import RefreshToken


from .models import Users
from .serializers import RegisterSerializer, LoginSerializer, VerifiedEmailSerializer
from .email import send_otp_email_via
# Create your views here.
class RegisterView(APIView):
    def post(self, request):
        try:
            serializer= RegisterSerializer(data=request.data)

            if serializer.is_valid():
                serializer.save()
                send_otp_email_via(serializer.data['email'])
                return Response({
                    'status': 200,
                    'message': 'register successfull',
                    'data': serializer.data
                })

            return Response({
                'status': 200,
                'message': 'register successfull',
                'data': serializer.errors
            })
        
        except Exception as e:
            print(e)
            return Response({
                "status": 500,
                "message": "Something went wrong",
                "error": str(e)
            })
        
class LoginView(APIView):
        def post(self, request):
            try:

                serializer= LoginSerializer(data= request.data)
                
                if serializer.is_valid():
                    email= serializer.validated_data.get('email')
                    password= serializer.validated_data.get('password')

                    user= authenticate(email=email, password=password)
                    if user is None:
                        return Response({
                            'status': 400,
                            'message': 'your not found!'
                        })
                    
                    if not user.is_verified:
                        return Response({
                            'status': 400,
                            'message': 'your account not verified, please verified your email'
                        })
                    

                        
                    refresh= RefreshToken.for_user(user)


                    return Response({
                    'status': 200,
                    'message': 'Login successful',
                    'access_token': str(refresh.access_token),
                    'refresh_token': str(refresh)
                    })
                return Response({
                        'status': 200,
                        'message': 'something went wrong',
                        'data': serializer.errors
                    })
            except Exception as e:
                print(e)
                return Response({
                    'status': 500,
                    'message': 'something wrong',
                    'data': str(e)
                })
            

class EmailVerifyView(APIView):
    def post(self, request):
        try:
            serializer= VerifiedEmailSerializer(data= request.data)
            if serializer.is_valid():
                email= serializer.validated_data.get('email')
                otp= serializer.validated_data.get('otp')
                
                user_qs= Users.objects.filter(email=email)

                if not user_qs.exists():
                    return Response({
                        'status': 400,
                        'message': 'Invalid Email', 
                    })
                user= user_qs.first()

                if user.otp != otp:
                    return Response({
                    
                        'status': 400,
                        'message': 'Wrong OTP'
                    })
                
                user.is_verified= True
                user.save()
                return Response({
                    'status': 200,
                    'message': 'email verify successfully',
                    'data': {}
                })
            return Response({
                'status': 400,
                'message': 'something wrong'
            })

        except Exception as e:
            print(e)
            return Response({
                'status': 500,
                'message': 'Something went wrong',
                'error': str(e)
            })
