import pytest
from pyspark.sql import SparkSession, Row
from product_category import get_product_category_pairs


@pytest.fixture(scope="module")
def spark():
    spark = SparkSession.builder.master("local[*]").appName("test").getOrCreate()
    yield spark
    spark.stop()


def test_product_category_pairs(spark):
    # Тестовые данные
    products = spark.createDataFrame([
        Row(product_id=1, product_name="A"),
        Row(product_id=2, product_name="B")
    ])

    categories = spark.createDataFrame([
        Row(category_id=1, category_name="X")
    ])

    product_categories = spark.createDataFrame([
        Row(product_id=1, category_id=1)
    ])

    # Вызов метода
    result = get_product_category_pairs(products, categories, product_categories)

    # Преобразуем результат в список кортежей для удобной проверки
    data = [(row['product_name'], row['category_name']) for row in result.collect()]

    # Проверки
    assert ("A", "X") in data  # продукт с категорией
    assert ("B", None) in data  # продукт без категории
    assert len(data) == 2  # общее количество строк совпадает
