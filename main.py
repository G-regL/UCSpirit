import marimo

__generated_with = "0.20.4"
app = marimo.App()


@app.cell
def _():
    import polars as pl
    from dotenv import load_dotenv

    import os

    # load_dotenv()

    # uri = f"mysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT', '3306')}/{os.getenv('DB_NAME')}" 
    # query = "SELECT * FROM uo_spirit"
    # spirit = pl.read_database_uri(query, uri)  

    # spirit
    return


if __name__ == "__main__":
    app.run()
