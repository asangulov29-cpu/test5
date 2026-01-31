from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import * # Бардык view-ларды чакыруу
router = DefaultRouter()

# Ар бирине уникалдуу 'basename' кошуп чыгабыз
router.register(r'clothes', ClothingViewSet, basename='clothing')
router.register(r'shoes', ShoesViewSet, basename='shoes')
router.register(r'pants', PantsViewSet, basename='pants')
router.register(r'accessories', AccessoriesViewSet, basename='accessories')
router.register(r'suits', SuitsViewSet, basename='suits')
router.register(r'sportswear', SportswearViewSet, basename='sportswear')

urlpatterns = [
    path('api/', include(router.urls)), # Сиздин API дарегиңиз
    path('', index, name='index'),      # Сиздин башкы бетиңиз (HTML)
]