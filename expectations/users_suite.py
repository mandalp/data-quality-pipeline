import great_expectations as gx

def run_expectations(df):
    context = gx.get_context()

    # conecta o DataFrame como datasource
    datasource = context.sources.add_or_update_pandas(name="users_source")
    asset = datasource.add_dataframe_asset(name="users_asset")
    batch = asset.build_batch_request(dataframe=df)

    # cria a suite de expectations
    suite_name = "users_suite"
    context.add_or_update_expectation_suite(suite_name)

    validator = context.get_validator(
        batch_request=batch,
        expectation_suite_name=suite_name
    )

    # --- campos obrigatórios existem ---
    for col in ["id", "name", "email", "phone", "emailDomain", "phoneDigits", "companyKey"]:
        validator.expect_column_to_exist(col)

    # --- nenhum nulo ---
    for col in ["id", "name", "email", "emailDomain", "phoneDigits", "companyKey"]:
        validator.expect_column_values_to_not_be_null(col)

    # --- unicidade ---
    validator.expect_column_values_to_be_unique("id")
    validator.expect_column_values_to_be_unique("email")
    validator.expect_column_values_to_be_unique("companyKey")

    # --- contagem de linhas ---
    validator.expect_table_row_count_to_equal(10)

    # --- formatos via regex ---
    validator.expect_column_values_to_match_regex("email", r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    validator.expect_column_values_to_not_match_regex("emailDomain", r"@")
    validator.expect_column_values_to_match_regex("phoneDigits", r"^\d{7,}$")
    validator.expect_column_values_to_match_regex("companyKey", r"^[a-z0-9-]+$")

    # salva e roda
    validator.save_expectation_suite()
    results = validator.validate()

    # gera o relatório HTML (Data Docs)
    context.build_data_docs()
    context.open_data_docs()

    return results