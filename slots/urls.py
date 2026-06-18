from rest_framework.routers import DefaultRouter

from .views import SlotViewSet

router = DefaultRouter()

router.register(
    'slots',
    SlotViewSet,
    basename='slot'
)

urlpatterns = router.urls