from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model
from .serializers import RegisterSerializer, UserProfileSerializer, BankDetailSerializer
from .models import BankDetail
from rest_framework.permissions import IsAuthenticated



User = get_user_model()


# 🔐 LOGIN VIEW
@api_view(['POST'])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({'detail': 'Please provide both username and password.'}, status=400)

    user = authenticate(username=username, password=password)
    if user is not None:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'message': 'Login successful'
        })
    else:
        return Response({'detail': 'Invalid credentials'}, status=401)


# 📝 REGISTER VIEW
@api_view(['POST'])
def register(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    phone = request.data.get('phone')

    if not username or not email or not password or not phone:
        return Response({'error': 'All fields are required'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, email=email, password=password)
    user.phone = phone
    user.save()

    return Response({'message': 'Registration successful'}, status=status.HTTP_201_CREATED)


# ✅ OPTIONAL: GENERIC REGISTER VIEW
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    
class CommissionOverviewView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Dummy example. Replace this with your real Commission model.
        data = {
            "labels": ["April", "May", "June", "July", "August"],
            "commissions": [1200, 1500, 1000, 800, 1700]
        }
        return Response(data)


# 👤 PROFILE VIEW (GET + PUT)
class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        serializer = UserProfileSerializer(request.user, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


# 💳 BANK DETAIL VIEW
class BankDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        try:
            detail = request.user.bank_detail
            serializer = BankDetailSerializer(detail)
            return Response(serializer.data)
        except BankDetail.DoesNotExist:
            return Response({"detail": "No bank details yet."}, status=404)

    def post(self, request):
        try:
            if hasattr(request.user, 'bank_detail'):
                return Response({"error": "Bank details already exist. Use PUT to update."}, status=400)

            serializer = BankDetailSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(user=request.user)
                return Response(serializer.data, status=201)
            return Response(serializer.errors, status=400)
        except Exception as e:
            return Response({"error": str(e)}, status=500)

    def put(self, request):
        try:
            detail = request.user.bank_detail
            serializer = BankDetailSerializer(detail, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=400)
        except BankDetail.DoesNotExist:
            return Response({"error": "Bank details not found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
