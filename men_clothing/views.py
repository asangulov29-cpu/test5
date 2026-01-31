from django.shortcuts import render
from rest_framework import viewsets
from .models import Clothing  # Оставляем вашу текущую модель
from .serializers import ClothingSerializer
from django.shortcuts import render
from .models import Clothing

def index(request):
    # Если в базе нет данных, создаем начальный список (ваши данные из фото)
    if Clothing.objects.count() == 0:
        initial_items = [
            {"name": "Рубашка Casual", "category": "Рубашки", "size": "M", "price": 29.99},
            {"name": "Рубашка Formal", "category": "Рубашки", "size": "L", "price": 49.50},
            {"name": "Джинсы Slim", "category": "Джинсы", "size": "M", "price": 44.99},
            {"name": "Худи Black", "category": "Кофты", "size": "L", "price": 39.99},
            # Добавьте остальные товары здесь...
        ]
        for item in initial_items:
            Clothing.objects.create(**item)

    clothes = Clothing.objects.all()
    categories_dict = {}
    for item in clothes:
        categories_dict.setdefault(item.category, []).append(item)

    return render(request, 'men_clothing/index.html', {'categories': categories_dict})

# Данные для инициализации (оставляем как есть)
initial_items = [
    {"name": "Рубашка Casual", "category": "Рубашки", "size": "M", "price": 29.99},
    {"name": "Рубашка Formal", "category": "Рубашки", "size": "L", "price": 49.50},
    {"name": "Рубашка Slim Fit", "category": "Рубашки", "size": "S", "price": 39.75},
    {"name": "Джинсы Slim", "category": "Джинсы", "size": "M", "price": 44.99},
    {"name": "Джинсы Regular", "category": "Джинсы", "size": "L", "price": 52.00},
    {"name": "Джинсы Relaxed", "category": "Джинсы", "size": "XL", "price": 48.50},
    {"name": "Футболка Basic", "category": "Футболки", "size": "S", "price": 19.99},
    {"name": "Футболка Print", "category": "Футболки", "size": "M", "price": 24.99},
    {"name": "Футболка Polo", "category": "Футболки", "size": "L", "price": 29.50},
    {"name": "Худи Black", "category": "Кофты", "size": "L", "price": 39.99},
    {"name": "Свитер Grey", "category": "Кофты", "size": "M", "price": 34.50},
    {"name": "Кардиган Blue", "category": "Кофты", "size": "XL", "price": 45.00},
    {"name": "Пиджак Classic", "category": "Пиджаки", "size": "L", "price": 99.99},
    {"name": "Пиджак Modern", "category": "Пиджаки", "size": "M", "price": 109.99},
    {"name": "Пиджак Slim", "category": "Пиджаки", "size": "S", "price": 120.00},
    {"name": "Шорты Sport", "category": "Спортивная одежда", "size": "M", "price": 24.99},
    {"name": "Толстовка Sport", "category": "Спортивная одежда", "size": "L", "price": 44.99},
    {"name": "Костюм Sport", "category": "Спортивная одежда", "size": "XL", "price": 59.99},
]


# API View (оставляем для работы DRF)
class ClothingViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.all()
    serializer_class = ClothingSerializer


# Обновленная функция index
def index(request):
    # 1. Если база пуста, заполняем её
    if Clothing.objects.count() == 0:
        for item in initial_items:
            Clothing.objects.create(**item)

    # 2. Получаем все товары
    clothes = Clothing.objects.all()

    # 3. Группируем товары по категориям (логика из вашего старого кода)
    categories_dict = {}
    for item in clothes:
        categories_dict.setdefault(item.category, []).append(item)

    # 4. Отправляем словарь в шаблон
    return render(request, 'men_clothing/index.html', {'categories': categories_dict})
# Жаңы 5 ViewSet (Кызыл шилтемелер үчүн)

class ShoesViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.filter(category="Бут кийим") # Мисалы
    serializer_class = ClothingSerializer

class AccessoriesViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.filter(category="Аксессуарлар")
    serializer_class = ClothingSerializer

class PantsViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.filter(category="Джинсы")
    serializer_class = ClothingSerializer

class SuitsViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.filter(category="Пиджаки")
    serializer_class = ClothingSerializer

class SportswearViewSet(viewsets.ModelViewSet):
    queryset = Clothing.objects.filter(category="Спортивная одежда")
    serializer_class = ClothingSerializer