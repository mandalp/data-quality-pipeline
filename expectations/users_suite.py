import great_expectations as gx


def run_expectations(df, data_type="users"):
    """Executa validações Great Expectations baseadas no tipo de dado"""
    context = gx.get_context()

    # Conecta o DataFrame como datasource
    datasource = context.sources.add_or_update_pandas(name="data_source")
    asset = datasource.add_dataframe_asset(name="data_asset")
    batch = asset.build_batch_request(dataframe=df)

    # Cria a suite de expectations
    suite_name = f"{data_type}_suite"
    context.add_or_update_expectation_suite(suite_name)

    validator = context.get_validator(
        batch_request=batch,
        expectation_suite_name=suite_name
    )

    # Executa validações específicas por tipo
    if data_type == "users":
        _validate_users(validator)
    elif data_type == "posts":
        _validate_posts(validator)
    else:
        _validate_generic(validator)

    # Salva e roda validações
    validator.save_expectation_suite()
    results = validator.validate()

    # Gera o relatório HTML (Data Docs)
    context.build_data_docs()
    context.open_data_docs()

    return results


def _validate_users(validator):
    """Validações específicas para dados de usuários"""
    required_fields = ["id", "name", "email", "phone", "emailDomain", "phoneDigits", "companyKey"]
    
    for field in required_fields:
        validator.expect_column_to_exist(field)
        validator.expect_column_values_to_not_be_null(field)

    validator.expect_column_values_to_be_unique("id")
    validator.expect_column_values_to_be_unique("email")
    validator.expect_column_values_to_be_unique("companyKey")
    validator.expect_table_row_count_to_equal(10)
    
    validator.expect_column_values_to_match_regex("email", r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    validator.expect_column_values_to_not_match_regex("emailDomain", r"@")
    validator.expect_column_values_to_match_regex("phoneDigits", r"^\d{7,}$")
    validator.expect_column_values_to_match_regex("companyKey", r"^[a-z0-9-]+$")


def _validate_posts(validator):
    """Validações específicas para dados de posts"""
    required_fields = ["id", "userId", "title", "body", "titleLength", "titleWordCount", "bodyLength", "bodyWordCount", "totalLength"]
    
    for field in required_fields:
        validator.expect_column_to_exist(field)
        validator.expect_column_values_to_not_be_null(field)

    validator.expect_column_values_to_be_unique("id")
    validator.expect_table_row_count_to_equal(100)
    
    validator.expect_column_values_to_be_of_type("id", "int64")
    validator.expect_column_values_to_be_of_type("userId", "int64")
    validator.expect_column_values_to_be_of_type("title", "object")
    validator.expect_column_values_to_be_of_type("body", "object")
    
    validator.expect_column_values_to_be_between("titleLength", 1, 200)
    validator.expect_column_values_to_be_between("bodyLength", 1, 1000)
    validator.expect_column_values_to_be_between("totalLength", 2, 1200)


def _validate_generic(validator):
    """Validações genéricas para qualquer tipo de dado"""
    validator.expect_table_row_count_to_be_between(1, 10000)