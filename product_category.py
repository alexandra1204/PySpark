from pyspark.sql import DataFrame


def get_product_category_pairs(products: DataFrame, categories: DataFrame, product_categories: DataFrame) -> DataFrame:
    """
    Возвращает DataFrame с колонками:
    - product_name
    - category_name (может быть None, если категории нет)

    products: DataFrame с колонками ['product_id', 'product_name']
    categories: DataFrame с колонками ['category_id', 'category_name']
    product_categories: DataFrame с колонками ['product_id', 'category_id']
    """
    # Соединяем продукты с их категориями через промежуточную таблицу
    joined = products.join(product_categories, "product_id", "left") \
        .join(categories, "category_id", "left") \
        .select("product_name", "category_name")

    return joined
