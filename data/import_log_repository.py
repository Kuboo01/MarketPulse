from data.database import get_connection


def save_import_log(
        stock_id,
        provider,
        status,
        http_status=None,
        valid_records=0,
        invalid_records=0,
        error_message=None
):
    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:
            # Insert the import result into the database
            cursor.execute(
                """
                INSERT INTO data_import_logs
                    (stock_id, provider, status, http_status, valid_records, invalid_records, error_message)
                VALUES (%s, %s, %s, %s, %s, %s, %s);
                """,
                (
                    stock_id,
                    provider,
                    status,
                    http_status,
                    valid_records,
                    invalid_records,
                    error_message
                )
            )



def get_daily_request_count(provider):
    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:
            # Count today's import attempts for the selected provider
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM data_import_logs
                WHERE provider = %s
                    AND imported_at >= (
                        date_trunc('day', NOW() AT TIME ZONE 'UTC')
                        AT TIME ZONE 'UTC'
                    );
                """,
                (provider,)
            )

            return cursor.fetchone()[0]