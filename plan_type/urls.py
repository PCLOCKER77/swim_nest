from rest_framework.routers import DefaultRouter

from .views import PlanTypeViewSet


router = DefaultRouter()

router.register(
    'plan-types',
    PlanTypeViewSet,
    basename='plan-type'
)

urlpatterns = router.urls