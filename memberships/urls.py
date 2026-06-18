from rest_framework.routers import DefaultRouter

from .views import MembershipViewSet

router = DefaultRouter()

router.register('plans', MembershipViewSet)

urlpatterns = router.urls