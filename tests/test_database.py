def test_database_initialization(db_manager):
    """Test that the database initializes correctly."""

    assert db_manager is not None

    with db_manager.get_connection() as conn:
        cursor = conn.cursor()

        # Verify Papers table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = {row[0] for row in cursor.fetchall()}

        assert "Papers" in tables

        # Verify required columns exist
        cursor.execute("PRAGMA table_info(Papers)")
        columns = {row[1] for row in cursor.fetchall()}

        expected_columns = {
            "id",
            "title",
            "authors",
            "year",
            "domain",
            "summary",
            "jsonContent",
            "createdAt",
            "status",
            "filename",
            "errorMessage",
            "abstract",
            "research_domain",
            "dataset",
            "algorithm",
            "evaluation_metrics",
            "key_contributions",
            "keywords",
            "filepath",
            "isFavorite",
            "isPinned",
            "methodology",
        }

        assert expected_columns.issubset(columns)


def test_database_connection(db_manager):
    """Test that the database connection can be established."""

    with db_manager.get_connection() as conn:
        assert conn is not None

        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        assert cursor.fetchone()[0] == 1


def test_database_can_insert_and_read(db_manager):
    """Test basic SQLite functionality."""

    with db_manager.get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO Papers (
                id,
                title,
                authors,
                year,
                summary,
                createdAt
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                "test-id",
                "Test Paper",
                "[]",
                "2025",
                "Test Summary",
                "2025-01-01T00:00:00",
            ),
        )

        conn.commit()

        cursor.execute("SELECT title FROM Papers WHERE id = ?", ("test-id",))
        row = cursor.fetchone()

        assert row is not None
        assert row[0] == "Test Paper"
